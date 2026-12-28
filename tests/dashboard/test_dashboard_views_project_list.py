import pytest
from django.urls import reverse
from django.utils.translation import gettext as _

from adhocracy4.projects.models import Project
from adhocracy4.test.helpers import assert_template_response
from meinberlin.apps.maps.models import MapLayer


@pytest.mark.django_db
def test_dashboard_project_list_view(
    project_factory, bplan_factory, organisation, client
):
    project_1 = project_factory(organisation=organisation)
    project_2 = project_factory(organisation=organisation)
    project_3 = project_factory()
    assert project_3.organisation != organisation
    bplan = bplan_factory(organisation=organisation)
    assert bplan.organisation == organisation
    initiator = organisation.initiators.first()
    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=initiator.email, password="password")
    response = client.get(url)
    assert_template_response(response, "a4dashboard/project_list.html")
    assert project_1 in response.context_data["project_list"]
    assert project_2 in response.context_data["project_list"]
    assert project_3 not in response.context_data["project_list"]
    assert bplan not in response.context_data["project_list"]


@pytest.mark.django_db
def test_dashboard_project_list_view_user(user, organisation, client):
    assert user not in organisation.initiators.all()
    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=user.email, password="password")
    response = client.get(url)
    assert response.status_code == 403


@pytest.mark.django_db
def test_dashboard_project_list_view_group_member(
    project_factory, bplan_factory, organisation, client, user_factory, group_factory
):
    group1 = group_factory()
    group_member = user_factory.create(groups=(group1,))
    organisation.groups.add(group1)
    project_1 = project_factory(organisation=organisation)
    project_1.group = group1
    project_1.save()
    project_2 = project_factory(organisation=organisation)
    project_3 = project_factory()
    assert project_3.organisation != organisation
    bplan = bplan_factory(organisation=organisation)
    bplan.group = group1
    bplan.save()
    assert bplan.organisation == organisation
    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=group_member.email, password="password")
    response = client.get(url)
    assert_template_response(response, "a4dashboard/project_list.html")
    assert project_1 in response.context_data["project_list"]
    assert project_2 not in response.context_data["project_list"]
    assert project_3 not in response.context_data["project_list"]
    assert bplan not in response.context_data["project_list"]


@pytest.mark.django_db
def test_dashboard_project_list_view_group_member_multiple_groups(
    project_factory, organisation, client, user_factory, group_factory
):
    group1 = group_factory()
    group2 = group_factory()
    other_group = group_factory()
    organisation.groups.add(group1, group2)
    group_member = user_factory.create(groups=(group1, group2))

    project_1 = project_factory(organisation=organisation)
    project_1.group = group1
    project_1.save()
    project_2 = project_factory(organisation=organisation)
    project_2.group = group2
    project_2.save()
    project_out = project_factory(organisation=organisation)
    project_out.group = other_group
    project_out.save()

    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=group_member.email, password="password")
    response = client.get(url)

    assert response.status_code == 200
    assert project_1 in response.context_data["project_list"]
    assert project_2 in response.context_data["project_list"]
    assert project_out not in response.context_data["project_list"]


@pytest.mark.django_db
def test_dashboard_project_list_view_group_member_empty_state(
    organisation, client, user_factory, group_factory
):
    group = group_factory()
    organisation.groups.add(group)
    group_member = user_factory.create(groups=(group,))
    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=group_member.email, password="password")
    response = client.get(url)

    assert response.status_code == 200
    assert len(response.context_data["project_list"]) == 0
    assert _("We could not find any projects.") in response.content.decode()


@pytest.mark.django_db
def test_dashboard_project_list_view_group_membership_changes(
    project_factory, organisation, client, user_factory, group_factory
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(other_group,))

    project = project_factory(organisation=organisation)
    project.group = group
    project.save()

    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=group_member.email, password="password")

    response = client.get(url)
    assert project not in response.context_data["project_list"]

    group_member.groups.add(group)
    response = client.get(url)
    assert project in response.context_data["project_list"]

    group_member.groups.remove(group)
    response = client.get(url)
    assert project not in response.context_data["project_list"]

    project_edit_url = reverse(
        "a4dashboard:project-edit", kwargs={"project_slug": project.slug}
    )
    response = client.get(project_edit_url)
    assert response.status_code == 403


@pytest.mark.django_db
def test_dashboard_project_edit_view_denied_for_other_group(
    project_factory, organisation, client, user_factory, group_factory
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(group,))

    other_project = project_factory(organisation=organisation)
    other_project.group = other_group
    other_project.save()

    url = reverse(
        "a4dashboard:project-edit", kwargs={"project_slug": other_project.slug}
    )
    client.login(username=group_member.email, password="password")
    response = client.get(url)

    assert response.status_code == 403


@pytest.mark.django_db
def test_dashboard_project_list_view_initiator_sees_group_projects(
    project_factory, organisation, client, group_factory
):
    group = group_factory()
    organisation.groups.add(group)
    project = project_factory(organisation=organisation)
    project.group = group
    project.save()
    initiator = organisation.initiators.first()

    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=initiator.email, password="password")
    response = client.get(url)

    assert response.status_code == 200
    assert project in response.context_data["project_list"]


@pytest.mark.django_db
def test_group_member_cannot_duplicate_other_group_project(
    project_factory, organisation, client, user_factory, group_factory
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(group,))

    other_project = project_factory(organisation=organisation)
    other_project.group = other_group
    other_project.save()

    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=group_member.email, password="password")
    response = client.post(url, {"duplicate": "", "project_pk": str(other_project.pk)})

    assert response.status_code == 404
    assert Project.objects.filter(organisation=organisation).count() == 1


@pytest.mark.django_db
def test_group_member_can_duplicate_own_group_project(
    project_factory, organisation, client, user_factory, group_factory
):
    group = group_factory()
    organisation.groups.add(group)
    group_member = user_factory.create(groups=(group,))

    project = project_factory(organisation=organisation)
    project.group = group
    project.save()

    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    client.login(username=group_member.email, password="password")
    response = client.post(url, {"duplicate": "", "project_pk": str(project.pk)})

    assert response.status_code == 302
    assert Project.objects.filter(organisation=organisation).count() == 2


@pytest.mark.django_db
def test_project_duplicate_copies_map_layers(
    project, module_factory, organisation, client
):
    module = module_factory(project=project, weight=0)
    MapLayer.objects.create(
        module=module,
        name="Straßenbäume",
        service_url="https://gdi.berlin.de/services/wms/baumbestand",
        layer_name="strassenbaeume",
        title="Straßenbäume",
        attribution="GDI Berlin",
        is_active=True,
        opacity=40,
    )
    MapLayer.objects.create(
        module=module,
        name="Anlagenbäume",
        service_url="https://gdi.berlin.de/services/wms/baumbestand",
        layer_name="anlagenbaeume",
        title="Anlagenbäume",
        attribution="GDI Berlin",
        is_active=False,
    )

    initiator = organisation.initiators.first()
    client.login(username=initiator.email, password="password")
    url = reverse(
        "a4dashboard:project-list", kwargs={"organisation_slug": organisation.slug}
    )
    response = client.post(url, {"duplicate": "", "project_pk": str(project.pk)})
    assert response.status_code == 302

    clone = project.__class__.objects.exclude(pk=project.pk).get(
        organisation=organisation
    )
    clone_module = clone.module_set.get(weight=0)
    copied = clone_module.map_layers.order_by("layer_name")
    assert [layer.layer_name for layer in copied] == [
        "anlagenbaeume",
        "strassenbaeume",
    ]
    assert [layer.is_active for layer in copied] == [False, True]
    assert [layer.opacity for layer in copied] == [100, 40]
    assert all(layer.attribution == "GDI Berlin" for layer in copied)
