import pytest
from django.utils.translation import gettext_lazy as _

from meinberlin.apps.mapideas.forms import MapIdeaForm


@pytest.mark.django_db
def test_mapidea_form_with_contact_mixins(module, area_settings_factory):
    area_settings_factory(module=module)
    form = MapIdeaForm(module=module, settings_instance=module.settings_instance)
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
        "contact_storage_consent",
    ]

    for field in fields:
        assert field in form.fields


@pytest.mark.django_db
def test_mapidea_form_labels_and_help_texts(module, area_settings_factory):
    area_settings_factory(module=module)
    form = MapIdeaForm(module=module, settings_instance=module.settings_instance)

    assert str(form.fields["image"].label) == str(_("File upload"))
    assert str(form.fields["category"].help_text) == str(
        _(
            "Assign your proposal to a category. This automatically appears in "
            "the display of your proposal. The list of all proposals can be "
            "filtered by category."
        )
    )
    assert str(form.fields["labels"].help_text) == str(
        _(
            "Specify your proposal with one or more labels. These will "
            "automatically appear in the display of your proposal. In addition, "
            "the list of all proposals can be filtered by labels."
        )
    )
