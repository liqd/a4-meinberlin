import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_project_plans_component_limits_plans_for_group_members(
    client,
    organisation,
    project_factory,
    plan_factory,
    user_factory,
    group_factory,
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(group,))

    project = project_factory(organisation=organisation)
    project.group = group
    project.save()
    own_plan = plan_factory(organisation=organisation, group=group)
    other_plan = plan_factory(organisation=organisation, group=other_group)

    url = reverse(
        "a4dashboard:dashboard-plans-edit", kwargs={"project_slug": project.slug}
    )
    client.login(username=group_member.email, password="password")

    response = client.get(url)
    assert response.status_code == 200
    assert set(response.context["form"].fields["plans"].queryset) == {own_plan}

    response = client.post(url, {"plans": other_plan.pk})
    assert response.status_code == 200
    project.refresh_from_db()
    assert list(project.plans.all()) == []

    response = client.post(url, {"plans": own_plan.pk})
    assert response.status_code == 302
    project.refresh_from_db()
    assert list(project.plans.all()) == [own_plan]


@pytest.mark.django_db
def test_plans_dropdown_limits_plans_for_group_members(
    client,
    organisation,
    project_factory,
    plan_factory,
    user_factory,
    group_factory,
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(group,))

    project = project_factory(organisation=organisation)
    project.group = group
    project.save()
    own_plan = plan_factory(
        organisation=organisation, group=group, title="Own group plan"
    )
    plan_factory(organisation=organisation, group=other_group, title="Other group plan")

    url = reverse("a4dashboard:plans-dropdown", kwargs={"project_slug": project.slug})
    client.login(username=group_member.email, password="password")
    response = client.get(url)

    assert response.status_code == 200
    content = response.content.decode()
    assert own_plan.title in content
    assert "Other group plan" not in content
