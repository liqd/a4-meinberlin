import pytest

from meinberlin.apps.newsletters.forms import NewsletterForm


@pytest.mark.django_db
def test_newsletter_form_limits_projects_for_group_members(
    organisation, project_factory, user_factory, group_factory
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(group,))

    own_project = project_factory(organisation=organisation)
    own_project.group = group
    own_project.save()
    other_project = project_factory(organisation=organisation)
    other_project.group = other_group
    other_project.save()

    form = NewsletterForm(user=group_member, organisation=organisation)
    assert set(form.fields["project"].queryset) == {own_project}

    initiator = organisation.initiators.first()
    form = NewsletterForm(user=initiator, organisation=organisation)
    assert set(form.fields["project"].queryset) == {own_project, other_project}
