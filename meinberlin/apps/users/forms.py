import collections

from allauth.account import forms as allauth_forms
from allauth.socialaccount.forms import SignupForm as SocialSignupForm
from django import forms
from django.contrib.auth import forms as auth_forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from django.utils.translation import ngettext

from meinberlin.apps.captcha.fields import CaptchaField
from meinberlin.apps.captcha.fields import get_captcha_widget
from meinberlin.apps.captcha.fields import is_captcha_enabled
from meinberlin.apps.notifications.models import NotificationSettings
from meinberlin.apps.organisations.models import Organisation
from meinberlin.apps.users.models import User


class UserAdminForm(auth_forms.UserChangeForm):
    def clean(self):
        groups = self.cleaned_data.get("groups")
        group_list = groups.values_list("id", flat=True)
        group_organisations = Organisation.objects.filter(
            groups__in=group_list
        ).values_list("name", flat=True)
        duplicates = [
            item
            for item, count in collections.Counter(group_organisations).items()
            if count > 1
        ]
        if duplicates:
            count = len(duplicates)
            message = ngettext(
                "User is member in more than one group "
                "in this organisation: %(duplicates)s.",
                "User is member in more than one group "
                "in these organisations: %(duplicates)s.",
                count,
            ) % {"duplicates": ", ".join(duplicates)}
            raise ValidationError(message)
        return self.cleaned_data

    def clean_username(self):
        username = self.cleaned_data["username"]
        try:
            user = User.objects.get(username__iexact=username)
            if user != self.instance:
                raise forms.ValidationError(
                    User._meta.get_field("username").error_messages["unique"]
                )
        except User.DoesNotExist:
            pass

        try:
            user = User.objects.get(email__iexact=username)
            if user != self.instance:
                raise forms.ValidationError(
                    User._meta.get_field("username").error_messages["used_as_email"]
                )
        except User.DoesNotExist:
            pass

        return username


class AddUserAdminForm(auth_forms.UserCreationForm):
    def clean_username(self):
        username = self.cleaned_data["username"]
        user = User.objects.filter(username__iexact=username)
        if user.exists():
            raise forms.ValidationError(
                User._meta.get_field("username").error_messages["unique"]
            )
        else:
            user = User.objects.filter(email__iexact=username)
            if user.exists():
                raise forms.ValidationError(
                    User._meta.get_field("username").error_messages["used_as_email"]
                )
        return username


# Fields of the multi step registration form and the step they belong to.
# Unknown fields are assigned to the last step so custom signup forms do not
# leak fields into the earlier steps.
SIGNUP_STEP_FIELDS = {
    "email": 1,
    "username": 1,
    "password1": 2,
    "password2": 2,
    "get_notifications": 3,
    "get_newsletters": 3,
    "terms_of_use": 3,
    "captcha": 3,
}
SIGNUP_LAST_STEP = 3


def signup_field_step(name):
    """Return the registration step a form field belongs to."""
    return SIGNUP_STEP_FIELDS.get(name, SIGNUP_LAST_STEP)


def restrict_fields_to_step(form, step):
    """Remove all fields that do not belong to ``step`` from ``form``."""
    for name in list(form.fields):
        if signup_field_step(name) != step:
            del form.fields[name]
    return form


def signup_error_step(form):
    """Return the earliest step that contains a validation error."""
    steps = [signup_field_step(name) for name in form.errors]
    return min(steps) if steps else SIGNUP_LAST_STEP


class TermsSignupForm(allauth_forms.SignupForm):
    terms_of_use = forms.BooleanField(
        label=_("Terms of use"),
        error_messages={
            "required": _(
                "Please accept the terms of use and privacy policy to continue."
            )
        },
    )
    get_newsletters = forms.BooleanField(
        label=_("Newsletter"),
        help_text=_(
            "Yes, I would like to receive e-mail newsletters about the projects "
            "I am following. I can undo this at any time in my user "
            "account settings."
        ),
        required=False,
    )
    get_notifications = forms.BooleanField(
        label=_("Notifications"),
        help_text=_(
            "Yes, I would like to be notified by e-mail about the start and "
            "end of participation opportunities. This applies to all projects "
            "I follow. I also receive an e-mail when someone comments on one "
            "of my contributions. I can adapt notification in my user account "
            "settings."
        ),
        required=False,
        initial=True,
    )
    captcha = CaptchaField(label=_("I am not a robot"))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].help_text = _(
            "Your username will appear publicly next to your posts."
        )
        self.fields["email"].widget.attrs["autofocus"] = True
        self.fields["email"].label = _("Email address")
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False
        if "captcha" in self.fields:
            self.fields["captcha"].widget = get_captcha_widget()
        if not is_captcha_enabled():
            del self.fields["captcha"]

    def save(self, request):
        user = super(TermsSignupForm, self).save(request)
        if user:
            notification_settings, _ = NotificationSettings.objects.get_or_create(
                user=user
            )
            notification_settings.update_email_settings(
                self.cleaned_data["get_notifications"],
                email_newsletter=self.cleaned_data["get_newsletters"],
            )
            return user


class GuestCreateForm(forms.Form):
    """Terms + captcha gate before a guest session is created.

    No user fields: the guest ``User`` is created by django-guest-user once this
    form validates.
    """

    terms_of_use = forms.BooleanField(label=_("Terms of use"))
    captcha = CaptchaField(label=_("I am not a robot"))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False
        if "captcha" in self.fields:
            self.fields["captcha"].widget = get_captcha_widget()
        if not is_captcha_enabled():
            del self.fields["captcha"]


class GuestConvertForm(TermsSignupForm):
    """Turn a guest ``User`` into a regular account.

    Reuses the regular signup fields/validation but updates the existing guest
    ``User`` instead of creating a new one. No captcha (the guest already
    passed one on creation).
    """

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        if "captcha" in self.fields:
            del self.fields["captcha"]
        self.fields["email"].required = True
        self.fields["username"].required = True
        self.fields["password1"].required = True
        self.fields["password2"].required = True

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(_("Email already in use."))
        return email

    def save(self, request):
        user = self.user
        user.email = self.cleaned_data["email"]
        user.username = self.cleaned_data["username"]
        user.set_password(self.cleaned_data["password1"])
        user.save()

        notification_settings, _ = NotificationSettings.objects.get_or_create(user=user)
        notification_settings.update_email_settings(
            self.cleaned_data["get_notifications"],
            email_newsletter=self.cleaned_data["get_newsletters"],
        )
        return user


class CustomLoginForm(allauth_forms.LoginForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False
        self.fields["login"].label = _("Username or email")


class CustomResetPasswordForm(allauth_forms.ResetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False


class CustomResetPasswordKeyForm(allauth_forms.ResetPasswordKeyForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False


class CustomSetPasswordForm(allauth_forms.SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False


class CustomChangePasswordForm(allauth_forms.ChangePasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False


class CustomAddEmailForm(allauth_forms.AddEmailForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["placeholder"] = False


class SocialTermsSignupForm(SocialSignupForm):
    terms_of_use = forms.BooleanField(label=_("Terms of use"))
    get_newsletters = forms.BooleanField(
        label=_("Newsletter"),
        help_text=_(
            "Yes, I would like to receive e-mail newsletters about "
            "the projects I am following."
        ),
        required=False,
    )
    get_notifications = forms.BooleanField(
        label=_("Notifications"),
        help_text=_(
            "Yes, I would like to be notified by e-mail about the "
            "start and end of participation opportunities. This "
            "applies to all projects I follow. I also receive an "
            "e-mail when someone comments on one of my "
            "contributions."
        ),
        required=False,
        initial=True,
    )
    email = forms.EmailField(widget=forms.HiddenInput())

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].help_text = _(
            "Your username will appear publicly next to your posts."
        )

    def save(self, request):
        user = super(SocialTermsSignupForm, self).save(request)
        user.get_newsletters = self.cleaned_data["get_newsletters"]
        user.get_notifications = self.cleaned_data["get_notifications"]
        user.save()
        return user
