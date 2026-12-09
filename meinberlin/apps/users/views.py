import time
from datetime import date
from datetime import datetime
from urllib.parse import urlparse

from allauth.account.views import EmailVerificationSentView
from allauth.account.views import LoginView
from allauth.account.views import LogoutView as AllauthLogoutView
from allauth.account.views import SignupView
from django.conf import settings
from django.contrib.messages import get_messages
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import HttpResponse
from django.shortcuts import redirect
from django.shortcuts import render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.generic import FormView
from guest_user.functions import is_guest_user
from guest_user.functions import maybe_create_guest_user

from .constants import GUEST_SWITCH_QUERY_PARAM
from .forms import SIGNUP_LAST_STEP
from .forms import SIGNUP_STEP_FIELDS
from .forms import GuestCreateForm
from .forms import restrict_fields_to_step
from .forms import signup_error_step


class LogoutView(AllauthLogoutView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["guest_switch_logout"] = (
            self.request.user.is_authenticated
            and is_guest_user(self.request.user)
            and self.request.GET.get(GUEST_SWITCH_QUERY_PARAM) == "1"
        )
        return context


class HtmxAuthMixin:
    """Serve auth forms as fragments and close the modal via HX-Redirect.

    When a request comes from htmx (``HX-Request`` header) the same page
    template is rendered against an empty layout (``htmx_layout``) so only the
    form fragment is returned. On a successful submit the view answers with
    ``HX-Redirect`` so htmx performs a full page navigation (e.g. back to the
    page the modal was opened from) instead of swapping the redirected page into
    the modal.
    """

    htmx_layout = "partial.html"

    def _is_htmx(self):
        return self.request.headers.get("HX-Request") == "true"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self._is_htmx():
            context["layout"] = self.htmx_layout
        return context

    def form_valid(self, form):
        response = super().form_valid(form)
        if self._is_htmx():
            location = getattr(response, "url", None)
            if location is None:
                location = response.get("Location")
            if location:
                return HttpResponse(status=204, headers={"HX-Redirect": str(location)})
        return response


class GuestCreateView(HtmxAuthMixin, FormView):
    """Terms + captcha gate; on submit start a guest session and redirect back."""

    form_class = GuestCreateForm
    template_name = "meinberlin_users/guest_create.html"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("/")
        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        next_url = self.request.POST.get("next") or self.request.GET.get("next")
        return next_url or "/"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["next"] = self.request.GET.get("next", "")
        return context

    def get_initial(self):
        initial = super().get_initial()
        initial["next"] = self.request.GET.get("next", "")
        return initial

    def form_valid(self, form):
        if self.request.user.is_anonymous:
            maybe_create_guest_user(self.request)
        return super().form_valid(form)


SIGNUP_WIZARD_SESSION_KEY = "signup_wizard"
SIGNUP_WIZARD_NEXT_KEY = "next"
SIGNUP_WIZARD_TIMESTAMP_KEY = "staged_at"
SIGNUP_WIZARD_MAX_AGE = 30 * 60
SIGNUP_WIZARD_DATA_FIELDS = tuple(
    name
    for name, step in SIGNUP_STEP_FIELDS.items()
    if step < SIGNUP_LAST_STEP and name not in ("password1", "password2")
)


class CustomSignupView(HtmxAuthMixin, SignupView):
    """Multi step registration on top of django-allauth.

    The first steps are validated and staged in the session. The last step
    submits the complete form to the regular allauth signup flow. Every step
    is rendered from the same partial, so it can be swapped into the auth modal
    or into the plain signup page via htmx.
    """

    template_name = "account/signup.html"
    template_name_partial = "account/signup/_wizard.html"

    def get(self, request, *args, **kwargs):
        requested_step = request.GET.get("step")
        session_data = self._session_data(request)
        if requested_step in ("1", "2", "3") and session_data:
            step = int(requested_step)
            form = (
                self._complete_form()
                if step == SIGNUP_LAST_STEP
                else self._step_form(step, initial=session_data)
            )
            return self._render_wizard(request, step, form)

        # A fresh start always discards data from a previous attempt.
        request.session.pop(SIGNUP_WIZARD_SESSION_KEY, None)
        next_url = request.GET.get("next") or request.POST.get("next")
        if next_url:
            request.session[SIGNUP_WIZARD_SESSION_KEY] = {
                SIGNUP_WIZARD_NEXT_KEY: next_url
            }
        initial = self._email_initial()
        return self._render_wizard(
            request, 1, self._step_form(1, initial=initial), initial=True
        )

    def post(self, request, *args, **kwargs):
        step = request.POST.get("signup_step")
        if step in ("1", "2"):
            return self._process_step(request, int(step))
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        form = kwargs.get("form")
        if form is not None and "email" in form.fields:
            context = super().get_context_data(**kwargs)
            context["enable_guest_users"] = getattr(
                settings, "A4_ENABLE_GUEST_USERS", False
            )
            return context

        # On steps without the email field allauth's verified-email prefill
        # would raise, so hide it for the rendering and restore it afterwards.
        session = self.request.session
        verified_email = session.pop("account_verified_email", None)
        try:
            context = super().get_context_data(**kwargs)
        finally:
            if verified_email:
                session["account_verified_email"] = verified_email
        context["enable_guest_users"] = getattr(
            settings, "A4_ENABLE_GUEST_USERS", False
        )
        return context

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        if self.request.method == "POST" and self.request.POST.get(
            "signup_step"
        ) not in ("1", "2"):
            session_data = self._session_data(self.request)
            if session_data:
                data = self.request.POST.copy()
                for name in SIGNUP_WIZARD_DATA_FIELDS:
                    if name in session_data and not data.get(name):
                        data[name] = session_data[name]
                if not data.get(SIGNUP_WIZARD_NEXT_KEY) and session_data.get(
                    SIGNUP_WIZARD_NEXT_KEY
                ):
                    data[SIGNUP_WIZARD_NEXT_KEY] = session_data[SIGNUP_WIZARD_NEXT_KEY]
                kwargs["data"] = data
        return kwargs

    def form_valid(self, form):
        email = form.cleaned_data.get("email", "")
        response = super().form_valid(form)
        # The success step renders its own message; do not show allauth's
        # verification banner on the next page as well.
        list(get_messages(self.request))
        self.request.session.pop(SIGNUP_WIZARD_SESSION_KEY, None)
        if self._is_htmx():
            self.request.session.pop("signup_email", None)
            context = self.get_context_data(form=form)
            context["email"] = email
            return render(self.request, "account/signup/_success.html", context)
        self.request.session["signup_email"] = email
        return response

    def form_invalid(self, form):
        step = signup_error_step(form)
        return self._render_wizard(self.request, step, form)

    def _process_step(self, request, step):
        form = self._step_form(
            step, data=request.POST, initial=self._session_data(request)
        )
        if form.is_valid():
            self._store_step_data(request, form.cleaned_data)
            if step == 1:
                step_form = self._step_form(2, initial=self._session_data(request))
                return self._render_wizard(request, 2, step_form)
            complete_form = self._complete_form()
            # Keep the passwords in the final form only, never in the session.
            complete_form.initial["password1"] = form.cleaned_data["password1"]
            complete_form.initial["password2"] = form.cleaned_data["password2"]
            return self._render_wizard(request, SIGNUP_LAST_STEP, complete_form)
        return self._render_wizard(request, step, form)

    def _store_step_data(self, request, cleaned_data):
        data = dict(self._session_data(request))
        for name in SIGNUP_WIZARD_DATA_FIELDS:
            if name in cleaned_data:
                value = cleaned_data[name]
                if isinstance(value, (date, datetime)):
                    value = value.isoformat()
                data[name] = value
        next_url = request.POST.get(SIGNUP_WIZARD_NEXT_KEY)
        if next_url:
            data[SIGNUP_WIZARD_NEXT_KEY] = next_url
        data[SIGNUP_WIZARD_TIMESTAMP_KEY] = time.time()
        request.session[SIGNUP_WIZARD_SESSION_KEY] = data

    def _session_data(self, request):
        data = request.session.get(SIGNUP_WIZARD_SESSION_KEY) or {}
        staged_at = data.get(SIGNUP_WIZARD_TIMESTAMP_KEY)
        if staged_at is not None and time.time() - staged_at > SIGNUP_WIZARD_MAX_AGE:
            request.session.pop(SIGNUP_WIZARD_SESSION_KEY, None)
            return {}
        return data

    def _email_initial(self):
        email = self.request.GET.get("email")
        if not email:
            return None
        try:
            validate_email(email)
        except ValidationError:
            return None
        return {"email": email}

    def _step_form(self, step, data=None, initial=None):
        form = self.get_form_class()(data=data, initial=initial)
        return restrict_fields_to_step(form, step)

    def _complete_form(self):
        form = self.get_form_class()()
        form.initial.update(self._session_data(self.request))
        return form

    def _next_url(self, request):
        session_data = self._session_data(request)
        return (
            session_data.get(SIGNUP_WIZARD_NEXT_KEY)
            or request.GET.get(SIGNUP_WIZARD_NEXT_KEY)
            or request.POST.get(SIGNUP_WIZARD_NEXT_KEY)
            or ""
        )

    def _render_wizard(self, request, step, form, initial=False):
        context = self.get_context_data(form=form)
        context["step_form"] = form
        context["signup_step"] = step
        context["signup_media"] = self.get_form_class()().media
        context["redirect_field_name"] = SIGNUP_WIZARD_NEXT_KEY
        context["redirect_field_value"] = self._next_url(request)
        if initial:
            template = self.template_name
        else:
            template = (
                self.template_name_partial if self._is_htmx() else self.template_name
            )
        return render(request, template, context)


class CustomEmailVerificationSentView(EmailVerificationSentView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["enable_guest_users"] = getattr(
            settings, "A4_ENABLE_GUEST_USERS", False
        )
        context["email"] = self.request.session.pop("signup_email", "")
        return context


class CustomLoginView(HtmxAuthMixin, LoginView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["enable_guest_users"] = getattr(
            settings, "A4_ENABLE_GUEST_USERS", False
        )
        if context.get("redirect_field_value"):
            return context

        referer = self.request.META.get("HTTP_REFERER", "")
        if not url_has_allowed_host_and_scheme(
            referer,
            allowed_hosts={self.request.get_host()},
            require_https=self.request.is_secure(),
        ):
            return context

        parsed = urlparse(referer)
        if parsed.path.startswith("/accounts/"):
            return context

        path = parsed.path
        if parsed.query:
            path = f"{path}?{parsed.query}"
        context["redirect_field_value"] = path
        return context
