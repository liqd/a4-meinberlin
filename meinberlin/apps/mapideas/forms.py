from django import forms
from django.utils.translation import gettext_lazy as _

from adhocracy4.categories.forms import CategorizableFieldMixin
from adhocracy4.labels.mixins import LabelsAddableFieldMixin
from meinberlin.apps.contrib.mixins import CategoryAndLabelAliasMixin
from meinberlin.apps.contrib.mixins import ContactInfoFormMixin
from meinberlin.apps.contrib.mixins import ImageRightOfUseMixin
from meinberlin.apps.maps.widgets import MapChoosePointWithLayerWidget

from . import models


class MapIdeaForm(
    ContactInfoFormMixin,
    CategorizableFieldMixin,
    LabelsAddableFieldMixin,
    ImageRightOfUseMixin,
    CategoryAndLabelAliasMixin,
    forms.ModelForm,
):
    def __init__(self, *args, **kwargs):
        self.settings = kwargs.pop("settings_instance")
        super().__init__(*args, **kwargs)
        self.fields["image"].label = _("File upload")
        self.fields["category"].help_text = _(
            "Assign your proposal to a category. This automatically appears in "
            "the display of your proposal. The list of all proposals can be "
            "filtered by category."
        )
        self.fields["labels"].help_text = _(
            "Specify your proposal with one or more labels. These will "
            "automatically appear in the display of your proposal. In addition, "
            "the list of all proposals can be filtered by labels."
        )
        self.fields["point"].widget = MapChoosePointWithLayerWidget(
            self.settings.module
        )
        self.fields["point"].error_messages["required"] = _(
            "Please locate your proposal on the map."
        )

    class Meta:
        model = models.MapIdea
        fields = [
            "name",
            "description",
            "image",
            "category",
            "labels",
            "point",
            "point_label",
            "allow_contact",
            "contact_email",
            "contact_phone",
        ]


class MapIdeaModerateForm(forms.ModelForm):
    class Meta:
        model = models.MapIdea
        fields = ["moderator_status"]
