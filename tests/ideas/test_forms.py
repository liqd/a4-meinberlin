import pytest
from django.utils.translation import gettext_lazy as _

from meinberlin.apps.ideas.forms import IdeaForm


@pytest.mark.django_db
def test_idea_form_with_mixins(module, category_alias_factory, label_alias_factory):
    form = IdeaForm(module=module)
    fields = [
        "name",
        "description",
        "image",
        "category",
        "labels",
        "right_of_use",
        "allow_contact",
        "contact_email",
        "contact_phone",
        "contact_storage_consent",
    ]

    for field in fields:
        assert field in form.fields

    assert form.fields["category"].label == _("Category")
    assert form.fields["labels"].label == _("Labels")

    category_alias = category_alias_factory(module=module)
    label_alias = label_alias_factory(module=module)
    form = IdeaForm(module=module)

    assert form.fields["category"].label == category_alias.title
    assert form.fields["labels"].label == label_alias.title


@pytest.mark.django_db
def test_idea_form_labels_and_help_texts(module):
    form = IdeaForm(module=module)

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
