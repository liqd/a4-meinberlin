import pytest
from django.contrib.auth.models import AnonymousUser

from meinberlin.apps.newsletters.scoping import projects_for_user


@pytest.mark.django_db
def test_projects_for_user_requires_organisation(user_factory):
    user = user_factory()
    assert list(projects_for_user(user, None)) == []


@pytest.mark.django_db
def test_projects_for_user_for_anonymous_user(organisation, project_factory):
    project_factory(organisation=organisation)
    assert list(projects_for_user(AnonymousUser(), organisation)) == []
    assert list(projects_for_user(None, organisation)) == []


@pytest.mark.django_db
def test_projects_for_user_limits_group_members_to_shared_groups(
    organisation, project_factory, group_factory, user_factory
):
    group = group_factory()
    other_group = group_factory()
    foreign_group = group_factory()
    organisation.groups.add(group, other_group)

    group_member = user_factory.create(groups=(group, foreign_group))

    own_project = project_factory(organisation=organisation)
    own_project.group = group
    own_project.save()
    other_project = project_factory(organisation=organisation)
    other_project.group = other_group
    other_project.save()
    ungrouped_project = project_factory(organisation=organisation)
    ungrouped_project.group = None
    ungrouped_project.save()
    foreign_project = project_factory(organisation=organisation)
    foreign_project.group = foreign_group
    foreign_project.save()

    assert set(projects_for_user(group_member, organisation)) == {own_project}


@pytest.mark.django_db
def test_projects_for_user_for_initiator_and_superuser(
    organisation, project_factory, group_factory, user_factory
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)

    project = project_factory(organisation=organisation)
    project.group = group
    project.save()
    other_project = project_factory(organisation=organisation)
    other_project.group = other_group
    other_project.save()

    initiator = organisation.initiators.first()
    assert set(projects_for_user(initiator, organisation)) == {
        project,
        other_project,
    }

    superuser = user_factory.create(is_superuser=True)
    assert set(projects_for_user(superuser, organisation)) == {
        project,
        other_project,
    }
