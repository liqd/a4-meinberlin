from django import forms
from django.apps import apps
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from adhocracy4.projects.models import Project

from . import models

Organisation = apps.get_model(settings.A4_ORGANISATIONS_MODEL)

BODY_HELP_TEXT = _(
    "Use headings to structure longer newsletters. Start with Heading 1 "
    "and do not skip heading levels. "
    "If you add an image, please ensure to set the width "
    "no larger than 650px and to provide an alternate text "
    "of the image. An alternate text serves as a textual "
    "description of the image content and is read out by "
    "screen readers. Describe the image in approx. 80 characters. "
    "Example: A busy square with people in summer."
)


def _project_queryset_for_user(user, organisation):
    project_qs = Project.objects.filter(organisation=organisation.id)
    if user and not user.is_superuser and not organisation.has_initiator(user):
        shared_groups = user.groups.all() & organisation.groups.all()
        project_qs = project_qs.filter(group__in=shared_groups)
    return project_qs


class NewsletterForm(forms.ModelForm):
    class Meta:
        model = models.Newsletter
        fields = [
            "sender_name",
            "sender",
            "receivers",
            "project",
            "organisation",
            "subject",
            "body",
        ]
        help_texts = {
            "body": BODY_HELP_TEXT,
        }

    class Media:
        js = (
            "ckeditor_heading_shortcuts.js",
            "newsletter_recipient_count.js",
        )

    def __init__(self, user=None, organisation=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        choices = [
            (value, string)
            for value, string in models.RECEIVER_CHOICES
            if value != models.PLATFORM or (user and user.is_superuser)
        ]
        self.fields["receivers"] = forms.ChoiceField(
            label=_("Receivers"),
            choices=choices,
            widget=forms.RadioSelect(),
        )

        project_qs = Project.objects
        if organisation:
            project_qs = _project_queryset_for_user(user, organisation)

        self.fields["project"] = forms.ModelChoiceField(
            label=_("Project"), queryset=project_qs, required=False, empty_label=None
        )
        project_field = self.fields["project"]
        project_field.widget.attrs["aria-describedby"] = "newsletter-recipient-count"

        self.fields["organisation"] = forms.ModelChoiceField(
            label=_("Organisation"),
            queryset=Organisation.objects,
            required=False,
            empty_label=None,
        )

    def clean(self):
        cleaned_data = super().clean()
        if int(
            cleaned_data.get("receivers")
        ) == models.PROJECT and not cleaned_data.get("project"):
            self.add_error("project", _("Select a Project"))


class RestrictedNewsletterForm(forms.ModelForm):
    class Meta:
        model = models.Newsletter
        fields = [
            "sender_name",
            "sender",
            "project",
            "receivers",
            "organisation",
            "subject",
            "body",
        ]
        help_texts = {
            "body": BODY_HELP_TEXT,
        }

    class Media:
        js = (
            "ckeditor_heading_shortcuts.js",
            "newsletter_recipient_count.js",
        )

    def __init__(self, user=None, organisation=None, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["receivers"].widget = forms.HiddenInput()

        project_qs = Project.objects
        if organisation:
            project_qs = _project_queryset_for_user(user, organisation)

        self.fields["project"] = forms.ModelChoiceField(
            label=_("Project"), queryset=project_qs, required=False, empty_label=None
        )
        project_field = self.fields["project"]
        project_field.widget.attrs["aria-describedby"] = "newsletter-recipient-count"
        project_field.label = _(
            "Receivers are all users " "which follow the following project:"
        )

        self.fields["organisation"] = forms.ModelChoiceField(
            label=_("Organisation"),
            queryset=Organisation.objects,
            required=False,
            empty_label=None,
        )
