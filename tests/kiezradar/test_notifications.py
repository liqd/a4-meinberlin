from datetime import timedelta

import pytest
from django.contrib.gis.geos import Point
from django.core import mail
from django.urls import reverse
from django.utils import timezone

from adhocracy4.dashboard import signals
from adhocracy4.test.helpers import setup_phase
from meinberlin.apps.budgeting import phases
from meinberlin.apps.kiezradar.models import SearchProfile
from meinberlin.apps.notifications.models import Notification


def _create_kiez_search_profile(user, apiclient, geojson_point_str):
    apiclient.force_authenticate(user)
    response = apiclient.post(
        reverse("kiezradar-list"),
        {
            "name": "My Kiez",
            "point": geojson_point_str,
            "radius": 600,
            "notifications": True,
        },
        format="json",
    )
    assert response.status_code == 201
    return SearchProfile.objects.get(source_kiezradar_id=response.data["id"])


def _publish_project_in_kiez(phase_factory):
    phase, module, project, _ = setup_phase(
        phase_factory,
        None,
        phases.CollectPhase,
        module__project__name="Berlin",
        module__project__description="Berlin project description only",
        module__project__organisation__name="Berlin Org",
    )
    project.point = Point(13.397788148643649, 52.52958586909979, srid=4326)
    project.save()
    now = timezone.now()
    phase.start_date = now - timedelta(days=1)
    phase.end_date = now + timedelta(days=1)
    phase.save()
    return project


@pytest.mark.django_db
def test_kiez_notifications_for_published_project(
    user, apiclient, geojson_point_str, phase_factory
):
    search_profile = _create_kiez_search_profile(user, apiclient, geojson_point_str)
    project = _publish_project_in_kiez(phase_factory)

    signals.project_published.send(sender=None, project=project, user=user)

    notification = Notification.objects.filter(
        recipient=user, search_profile=search_profile
    ).first()
    assert notification is not None
    assert notification.action.type == "project"
    assert notification.action.verb == "publish"
    assert len(mail.outbox) == 1
    assert mail.outbox[0].to == [user.email]


@pytest.mark.django_db
def test_kiez_notifications_respect_disabled_search_profile(
    user, apiclient, geojson_point_str, phase_factory
):
    search_profile = _create_kiez_search_profile(user, apiclient, geojson_point_str)
    search_profile.notification = False
    search_profile.save(update_fields=["notification"])
    project = _publish_project_in_kiez(phase_factory)

    signals.project_published.send(sender=None, project=project, user=user)

    assert not Notification.objects.filter(
        recipient=user, search_profile=search_profile
    ).exists()
    assert len(mail.outbox) == 0


@pytest.mark.django_db
def test_kiez_email_respects_disabled_notification_settings(
    user, apiclient, geojson_point_str, phase_factory
):
    search_profile = _create_kiez_search_profile(user, apiclient, geojson_point_str)
    user.notification_settings.update_email_settings(False)
    project = _publish_project_in_kiez(phase_factory)

    signals.project_published.send(sender=None, project=project, user=user)

    assert Notification.objects.filter(
        recipient=user, search_profile=search_profile
    ).exists()
    assert len(mail.outbox) == 0
