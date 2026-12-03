from django import forms
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from adhocracy4.dashboard.components.forms import ModuleDashboardForm
from adhocracy4.forms.fields import DateTimeField
from adhocracy4.registrations import models as registration_models
from adhocracy4.registrations.forms import AriaErrorMixin
from adhocracy4.registrations.forms import EventRegistrationForm
from meinberlin.apps.captcha.fields import CaptcheckCaptchaField

from . import models

# Module Area


class OfflineEventItemForm(ModuleDashboardForm):
    event_date = DateTimeField(
        time_format="%H:%M",
        required=True,
        require_all_fields=False,
        label=(_("Date"), _("Time")),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = models.OfflineEventItem
        fields = ["event_date"]
        required_for_project_publish = ["event_date"]


class OfflineEventBasicForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["name"].required = True
        self.fields["name"].label = _("Name of event")
        self.fields["event_type"].required = True
        self.fields["description"].required = True

    class Meta:
        from adhocracy4.modules import models as module_models

        model = models.OfflineEventItem
        fields = [
            "event_type",
            "name",
            "description",
        ]
        help_texts = {
            "description": _(
                "If you add an image, please provide an alternate text. "
                "It serves as a textual description of the image content "
                "and is read out by screen readers. Describe the image "
                "in approx. 80 characters. Example: A busy square with "
                "people in summer."
            ),
            "event_type": _(
                "Please describe in no more than 30 characters the event "
                "type, e.g. Information event or 3rd public workshop."
            ),
        }
        required_for_project_publish = "__all__"


class OfflineEventRegistrationForm(EventRegistrationForm):
    """Registration form with the platform captcha."""

    captcha = CaptcheckCaptchaField(label=_("I am not a robot"))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not (hasattr(settings, "CAPTCHA_URL") and settings.CAPTCHA_URL):
            del self.fields["captcha"]
        else:
            self.order_fields(["name", "email", "captcha", "consent"])


class OfflineEventRegistrationSettingsForm(AriaErrorMixin, forms.ModelForm):
    LIMIT_UNLIMITED = "unlimited"
    LIMIT_LIMITED = "limited"

    limit = forms.ChoiceField(
        choices=(
            (LIMIT_UNLIMITED, _("Unlimited")),
            (LIMIT_LIMITED, _("Limited")),
        ),
        widget=forms.RadioSelect,
        label="",
        required=False,
    )

    class Meta:
        model = registration_models.EventSettings
        fields = ["registration_enabled", "max_participants"]
        labels = {"max_participants": _("Number of seats")}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.is_bound:
            if self.instance.max_participants is None:
                self.fields["limit"].initial = self.LIMIT_UNLIMITED
                self.fields["max_participants"].initial = 20
            else:
                self.fields["limit"].initial = self.LIMIT_LIMITED
                self.fields["max_participants"].initial = self.instance.max_participants
        self.fields["max_participants"].help_text = ""
        self.fields["max_participants"].widget.attrs.update(
            {"min": 1, "aria-describedby": "registration-seats-help"}
        )

    def clean(self):
        cleaned_data = super().clean()

        if "limit" not in self.data:
            # The places fields were not editable/submitted
            # (registration is switched off), so keep the current settings.
            cleaned_data["limit"] = (
                self.LIMIT_LIMITED
                if self.instance.max_participants is not None
                else self.LIMIT_UNLIMITED
            )
            cleaned_data["max_participants"] = self.instance.max_participants
            return cleaned_data

        if cleaned_data.get("limit") == self.LIMIT_LIMITED and not cleaned_data.get(
            "max_participants"
        ):
            self.add_error("max_participants", _("Please enter the number of seats."))
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        if self.cleaned_data.get("limit") == self.LIMIT_UNLIMITED:
            instance.max_participants = None
        if commit:
            instance.save()
        return instance
