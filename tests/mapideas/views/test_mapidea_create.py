import pytest
from django.urls import reverse

from adhocracy4.test.helpers import assert_template_response
from adhocracy4.test.helpers import freeze_phase
from adhocracy4.test.helpers import redirect_target
from meinberlin.apps.mapideas import models
from meinberlin.apps.mapideas import phases
from meinberlin.test.helpers import GuestUserCreator


@pytest.mark.django_db
def test_anonymous_cannot_create_mapidea(client, phase_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )
    with freeze_phase(phase):
        count = models.MapIdea.objects.all().count()
        assert count == 0
        response = client.get(url)
        assert response.status_code == 302
        assert redirect_target(response) == "account_login"


@pytest.mark.django_db
def test_user_can_create_mapidea_during_active_phase(
    client, phase_factory, user, category_factory, area_settings_factory
):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    area_settings_factory(module=module)
    category = category_factory(module=module)
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )

    with freeze_phase(phase):
        count = models.MapIdea.objects.all().count()
        assert count == 0
        client.login(username=user.email, password="password")
        response = client.get(url)
        assert_template_response(
            response, "meinberlin_mapideas/mapidea_create_form.html"
        )
        mapidea = {
            "name": "MapIdea",
            "description": "description",
            "category": category.pk,
            "point": (0, 0),
            "point_label": "somewhere",
        }
        response = client.post(url, mapidea)
        assert response.status_code == 302
        assert redirect_target(response) == "mapidea-detail"
        assert response.url.endswith("?created=1")
        count = models.MapIdea.objects.all().count()
        assert count == 1


@pytest.mark.django_db
def test_user_cannot_create_mapidea_in_wrong_phase(client, phase_factory, user):
    phase = phase_factory(phase_content=phases.RatingPhase())
    module = phase.module
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )
    with freeze_phase(phase):
        response = client.get(url)
        assert response.status_code == 302
        client.login(username=user.email, password="password")
        response = client.get(url)
        assert response.status_code == 403


@pytest.mark.django_db
def test_admin_can_create_mapidea_in_wrong_phase(
    client, phase_factory, admin, category_factory, area_settings_factory
):
    phase = phase_factory(phase_content=phases.RatingPhase())
    module = phase.module
    area_settings_factory(module=module)
    category = category_factory(module=module)
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )
    with freeze_phase(phase):
        client.login(username=admin.email, password="password")
        response = client.get(url)
        assert_template_response(
            response, "meinberlin_mapideas/mapidea_create_form.html"
        )
        mapidea = {
            "name": "MapIdea",
            "description": "description",
            "category": category.pk,
            "point": (0, 0),
            "point_label": "somewhere",
        }
        response = client.post(url, mapidea)
        assert response.status_code == 302
        assert redirect_target(response) == "mapidea-detail"
        count = models.MapIdea.objects.all().count()
        assert count == 1


@pytest.mark.django_db
def test_create_view_renders_multistep_wizard_with_location_step(
    client, phase_factory, user, category_factory, area_settings_factory
):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    area_settings_factory(module=module)
    category_factory(module=module)
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )
    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        response = client.get(url)
        assert response.status_code == 200
        html = response.content.decode()
        assert "data-step-wizard" in html
        assert 'data-step-wizard-step="1"' in html
        assert 'data-step-wizard-step="2"' in html
        assert 'data-step-wizard-step="3"' in html
        assert 'data-step-wizard-step="4"' in html
        assert 'data-step-wizard-step="5"' not in html
        assert "data-step-wizard-progress" in html
        assert "data-step-wizard-status" in html
        assert "data-step-wizard-next" in html
        assert "data-step-wizard-submit" in html


@pytest.mark.django_db
def test_guest_create_view_has_no_contact_step(
    client, phase_factory, area_settings_factory
):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    project = module.project
    project.allow_guest_users = True
    project.save()
    area_settings_factory(module=module)
    guest = GuestUserCreator().create_guest_user()
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )

    with freeze_phase(phase):
        client.force_login(guest)
        response = client.get(url)
        assert response.status_code == 200
        html = response.content.decode()
        assert "Contact Information" not in html
        assert "Contact information" not in html
        assert html.count('data-step-wizard-step="') == 3


@pytest.mark.django_db
def test_validation_error_has_no_global_alert(
    client, phase_factory, user, category_factory, area_settings_factory
):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    area_settings_factory(module=module)
    category = category_factory(module=module)
    url = reverse(
        "meinberlin_mapideas:mapidea-create", kwargs={"module_slug": module.slug}
    )

    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        response = client.post(
            url,
            {
                "name": "MapIdea without point",
                "description": "description",
                "category": category.pk,
                "point": "",
                "point_label": "somewhere",
            },
        )
        assert response.status_code == 200
        html = response.content.decode()
        assert "Error during validation" not in html
        assert "Bitte verorten Sie Ihren Vorschlag auf der Karte." in html
