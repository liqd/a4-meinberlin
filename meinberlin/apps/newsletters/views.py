import logging
import re
from email.errors import HeaderParseError
from email.header import decode_header
from email.header import make_header

from allauth.account.models import EmailAddress
from bs4 import BeautifulSoup
from django.apps import apps
from django.conf import settings
from django.contrib import auth
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from django.http.response import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.utils.translation import ngettext
from django.views import generic

from adhocracy4 import transforms
from adhocracy4.dashboard import mixins as a4dashboard_mixins
from adhocracy4.follows.models import Follow
from adhocracy4.projects.models import Project
from adhocracy4.rules import mixins as rules_mixins
from meinberlin.apps.contrib import email_transforms

from . import emails
from . import models
from . import recipients
from .forms import NewsletterForm
from .forms import RestrictedNewsletterForm

Organisation = apps.get_model(settings.A4_ORGANISATIONS_MODEL)
User = auth.get_user_model()

logger = logging.getLogger(__name__)


class DashboardNewsletterRecipientCountView(
    a4dashboard_mixins.DashboardBaseMixin,
    generic.View,
):
    """Return the live number of followers of a selected project."""

    http_method_names = ["post"]
    permission_required = "a4projects.add_project"

    def get_permission_object(self):
        return self.organisation

    def post(self, request, *args, **kwargs):
        receivers = request.POST.get("receivers", "")
        project_id = request.POST.get("project", "")

        project = None
        if (
            receivers.isdigit()
            and int(receivers) == models.PROJECT
            and project_id.isdigit()
        ):
            project = Project.objects.filter(
                pk=project_id, organisation=self.organisation
            ).first()

        if project is None:
            return JsonResponse({"visible": False})

        count = recipients.get_newsletter_receivers(
            models.PROJECT, self.organisation, project
        ).count()
        text = ngettext(
            "This project has %(count)s follower. "
            "Your newsletter will be sent to this person.",
            "This project has %(count)s followers. "
            "Your newsletter will be sent to these people.",
            count,
        ) % {"count": count}

        return JsonResponse({"visible": True, "count": count, "text": text})


class DashboardNewsletterCreateView(
    a4dashboard_mixins.DashboardBaseMixin,
    rules_mixins.PermissionRequiredMixin,
    generic.CreateView,
):
    menu_item = "newsletter"
    model = models.Newsletter
    form_class = NewsletterForm
    permission_required = "a4projects.add_project"

    def get_permission_object(self):
        return self.organisation

    def _check_permission(self, organisation, user):
        return (
            user.is_superuser
            or organisation.has_initiator(user)
            or self._group_permission(organisation, user)
        )

    def _group_permission(self, organisation, user):
        org_groups = organisation.groups.all()
        user_groups = user.groups.all()
        return (org_groups & user_groups).count() > 0

    def get_email_kwargs(self):
        kwargs = {}
        kwargs.update({"organisation_pk": self.organisation.pk})
        return kwargs

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        kwargs["organisation"] = self.organisation

        kwargs["initial"] = {
            "sender_name": self.organisation.name,
            "sender": settings.CONTACT_EMAIL,
        }

        if not self._check_permission(self.organisation, self.request.user):
            kwargs["initial"]["receivers"] = models.PROJECT

        return kwargs

    def get_success_url(self):
        return reverse(
            "a4dashboard:newsletter-create",
            kwargs={"organisation_slug": self.organisation.slug},
        )

    def get_form(self):
        if self._check_permission(self.organisation, self.request.user):
            return NewsletterForm(**self.get_form_kwargs())
        else:
            return RestrictedNewsletterForm(**self.get_form_kwargs())

    def get_template_names(self):
        user = self.request.user
        if self.organisation.has_initiator(user) or user.is_superuser:
            return ["meinberlin_newsletters/newsletter_dashboard_form.html"]
        else:
            return [
                "meinberlin_newsletters/" "restricted_newsletter_dashboard_form.html"
            ]

    def form_valid(self, form):
        # Check if the current user is allowed to send to the selected org
        organisation = form.cleaned_data["organisation"]
        if not self._check_permission(organisation, self.request.user):
            raise PermissionDenied

        instance = form.save(commit=False)
        instance.creator = self.request.user
        instance.sent = timezone.now()
        instance.save()
        form.save_m2m()

        receivers = int(form.cleaned_data["receivers"])

        if receivers == models.PROJECT:
            participant_ids = Follow.objects.filter(
                project=form.cleaned_data["project"].pk, enabled=True
            ).values_list("creator", flat=True)

        elif receivers == models.ORGANISATION:
            participant_ids = (
                Follow.objects.filter(
                    project__organisation=organisation.pk, enabled=True
                )
                .values_list("creator", flat=True)
                .distinct()
            )

        elif receivers == models.INITIATOR:
            participant_ids = (
                Organisation.objects.get(pk=organisation.pk)
                .initiators.all()
                .values_list("pk", flat=True)
            )
        else:
            participant_ids = []

        if receivers == models.PLATFORM:
            emails.NewsletterEmailAll.send(instance, **self.get_email_kwargs())

        else:
            emails.NewsletterEmail.send(
                instance,
                participant_ids=list(participant_ids),
                **self.get_email_kwargs(),
            )
        messages.success(
            self.request,
            _("Newsletter has been saved and " "will be sent to the recipients."),
        )

        return HttpResponseRedirect(self.get_success_url())


class NewsletterPreviewMixin(a4dashboard_mixins.DashboardBaseMixin, generic.View):
    http_method_names = ["post"]
    permission_required = "a4projects.add_project"

    def get_permission_object(self):
        return self.organisation

    def get_newsletter(self):
        receivers = self.request.POST.get("receivers", "")
        valid_receivers = dict(models.RECEIVER_CHOICES)
        can_send_to_platform = self.request.user.is_superuser
        if (
            not receivers.isdigit()
            or int(receivers) not in valid_receivers
            or (int(receivers) == models.PLATFORM and not can_send_to_platform)
        ):
            receivers = models.PROJECT

        newsletter = models.Newsletter(
            creator=self.request.user,
            sender_name=self._clean_header(self.request.POST.get("sender_name", "")),
            sender=self._clean_sender(self.request.POST.get("sender", "")),
            subject=self._clean_header(self.request.POST.get("subject", "")),
            body=self.request.POST.get("body", ""),
            receivers=int(receivers),
            organisation=self.organisation,
        )

        project_id = self.request.POST.get("project", "")
        if project_id.isdigit():
            newsletter.project = Project.objects.filter(
                pk=project_id, organisation=self.organisation
            ).first()

        newsletter.body = transforms.clean_html_field(
            email_transforms.normalise_body(newsletter.body), "email-editor"
        )
        return newsletter

    @staticmethod
    def _clean_header(value):
        return re.sub(r"[\r\n]+", " ", value).strip()

    @staticmethod
    def _clean_sender(value):
        value = value.strip()
        if not value:
            return ""
        try:
            validate_email(value)
        except ValidationError:
            return ""
        return value


class DashboardNewsletterPreviewView(NewsletterPreviewMixin):
    def post(self, request, *args, **kwargs):
        newsletter = self.get_newsletter()
        email = emails.NewsletterEmail()
        subject, _, email_html = email.render_for_receiver(newsletter, request.user)
        reply_to = email.get_reply_to()

        context = {
            "subject": subject,
            "email_html": self._prepare_email_html(email_html),
            "recipient_count": self._get_recipient_count(newsletter),
            "from_email": self._decode_header(email.get_from_email()),
            "reply_to": self._decode_header(reply_to[0]) if reply_to else "",
            "preview_send_url": reverse(
                "a4dashboard:newsletter-preview-send",
                kwargs={"organisation_slug": self.organisation.slug},
            ),
        }
        return render(
            request,
            "meinberlin_newsletters/partials/newsletter_preview_modal.html",
            context,
        )

    def _get_recipient_count(self, newsletter):
        verified_emails = EmailAddress.objects.filter(verified=True).values("email")
        receivers = (
            User.objects.filter(notification_settings__email_newsletter=True)
            .filter(is_active=True)
            .filter(email__in=verified_emails)
        )

        participant_ids = None
        if newsletter.receivers == models.PROJECT:
            if not newsletter.project_id:
                return 0
            participant_ids = Follow.objects.filter(
                project_id=newsletter.project_id, enabled=True
            ).values_list("creator", flat=True)
        elif newsletter.receivers == models.ORGANISATION:
            participant_ids = Follow.objects.filter(
                project__organisation=self.organisation, enabled=True
            ).values_list("creator", flat=True)
        elif newsletter.receivers == models.INITIATOR:
            participant_ids = self.organisation.initiators.values_list("pk", flat=True)

        if participant_ids is None:
            return receivers.distinct().count()
        return receivers.filter(id__in=participant_ids).distinct().count()

    @staticmethod
    def _decode_header(value):
        try:
            return str(make_header(decode_header(value)))
        except (HeaderParseError, UnicodeError, ValueError):
            return value

    @staticmethod
    def _prepare_email_html(email_html):
        soup = BeautifulSoup(email_html, "html.parser")
        body = soup.body or soup

        for link in body.find_all("a", href=True):
            link["target"] = "_blank"
            link["rel"] = "noopener noreferrer"

        return body.decode_contents()


class DashboardNewsletterPreviewSendView(NewsletterPreviewMixin):
    def post(self, request, *args, **kwargs):
        newsletter = self.get_newsletter()
        context = {}

        if not newsletter.subject.strip():
            context["error"] = _("Please add a subject before sending a test email.")
        elif not request.user.email:
            context["error"] = _("Your account has no email address.")
        else:
            email = emails.NewsletterPreviewEmail(request.user)
            try:
                email.dispatch(
                    newsletter,
                    organisation_pk=self.organisation.pk,
                    participant_ids=[],
                )
            except Exception:
                logger.exception("Failed to send newsletter test email")
                context["error"] = _(
                    "The test email could not be sent. Please try again."
                )
            else:
                context["success"] = True
                context["receiver_email"] = request.user.email

        return render(
            request,
            "meinberlin_newsletters/partials/newsletter_test_status.html",
            context,
        )
