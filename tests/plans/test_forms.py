import pytest
from django import forms

from adhocracy4.images.validators import ImageAltTextValidator
from adhocracy4.projects.models import Topic
from meinberlin.apps.plans.forms import PlanForm
from meinberlin.apps.plans.forms import ProjectPlansDashboardForm


def test_plan_form_point_label_uses_auto_growing_textarea():
    form = PlanForm()
    widget = form.fields["point_label"].widget
    assert isinstance(widget, forms.Textarea)
    assert widget.attrs["rows"] == 1
    assert "js-auto-grow-textarea" in widget.attrs["class"]


@pytest.mark.django_db
def test_plan_form_metadata_required(organisation, plan_factory, ImagePNG):
    plan = plan_factory(organisation=organisation, image=ImagePNG, tile_image=ImagePNG)
    form = PlanForm(
        instance=plan,
        data={
            "title": "my changed title",
        },
    )
    assert not form.is_valid()
    assert "image_copyright" in form.errors
    assert "image_alt_text" in form.errors
    assert "tile_image_copyright" in form.errors
    assert "tile_image_alt_text" in form.errors


@pytest.mark.django_db
def test_plan_form_missing_alt_text(organisation, plan_factory):
    plan = plan_factory(organisation=organisation)
    form = PlanForm(
        instance=plan,
        data={
            "description": "description <img>",
        },
    )
    assert not form.is_valid()
    assert "description" in form.errors
    assert (
        form.errors["description"].data[0].messages[0] == ImageAltTextValidator.message
    )


@pytest.mark.django_db
def test_plan_form_with_point_as_dict_and_alt_text(
    organisation, plan_factory, geojson_point, administrative_district_factory
):
    plan = plan_factory(organisation=organisation)
    district = administrative_district_factory()
    form = PlanForm(
        instance=plan,
        data={
            "title": "title",
            "description": 'description <img alt="description">',
            "point": geojson_point,
            "point_label": "somewhere",
            "cost": "500",
            "topics": [Topic.objects.first()],
            "status": "0",
            "participation": "0",
            "participation_explanation": "exp",
            "district": district.id,
        },
    )
    assert "description" not in form.errors
    assert form.is_valid()


@pytest.mark.django_db
def test_project_plans_dashboard_form_limits_plans_for_group_members(
    organisation, project_factory, plan_factory, user_factory, group_factory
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

    form = ProjectPlansDashboardForm(instance=project, user=group_member)
    assert set(form.fields["plans"].queryset) == {own_plan}

    form = ProjectPlansDashboardForm(
        instance=project,
        data={"organisation": organisation.pk},
        user=group_member,
    )
    assert set(form.fields["plans"].queryset) == {own_plan}

    initiator = organisation.initiators.first()
    form = ProjectPlansDashboardForm(instance=project, user=initiator)
    assert set(form.fields["plans"].queryset) == {own_plan, other_plan}


@pytest.mark.django_db
def test_project_plans_dashboard_form_limits_to_user_groups_and_fails_closed(
    organisation, project_factory, plan_factory, user_factory, group_factory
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

    form = ProjectPlansDashboardForm(instance=project, user=group_member)
    assert set(form.fields["plans"].queryset) == {own_plan}
    assert other_plan not in form.fields["plans"].queryset

    form = ProjectPlansDashboardForm(instance=project, user=None)
    assert set(form.fields["plans"].queryset) == set()

    user_without_groups = user_factory.create()
    form = ProjectPlansDashboardForm(instance=project, user=user_without_groups)
    assert set(form.fields["plans"].queryset) == set()


@pytest.mark.django_db
def test_plan_form_with_point_as_str_and_alt_text(
    organisation, plan_factory, geojson_point_str, administrative_district_factory
):
    plan = plan_factory(organisation=organisation)
    district = administrative_district_factory()
    form = PlanForm(
        instance=plan,
        data={
            "title": "title",
            "description": 'description <img alt="description">',
            "point": geojson_point_str,
            "point_label": "somewhere else",
            "cost": "500",
            "topics": [Topic.objects.first()],
            "status": "0",
            "participation": "0",
            "participation_explanation": "exp",
            "district": district.id,
        },
    )
    assert "description" not in form.errors
    assert form.is_valid()
