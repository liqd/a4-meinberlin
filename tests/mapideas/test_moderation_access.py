import pytest
from django.urls import reverse

from adhocracy4.test.factories import PhaseFactory
from adhocracy4.test.helpers import assert_template_response
from adhocracy4.test.helpers import freeze_phase
from adhocracy4.test.helpers import setup_phase
from adhocracy4.test.helpers import setup_users
from meinberlin.apps.mapideas import phases
from meinberlin.test.factories.mapideas import MapIdeaFactory
from meinberlin.test.helpers import setup_group_members


def setup_mapidea_moderation():
    phase, module, project, item = setup_phase(
        PhaseFactory, MapIdeaFactory, phases.FeedbackPhase
    )
    anonymous, moderator, initiator = setup_users(project)
    with freeze_phase(phase):
        url = reverse(
            "meinberlin_mapideas:mapidea-moderate",
            kwargs={"pk": item.pk, "year": item.created.year},
        )
        return anonymous, moderator, initiator, url


@pytest.mark.django_db
def test_moderator_has_access(client):
    anonymous, moderator, initiator, url = setup_mapidea_moderation()
    assert client.login(username=moderator.email, password="password")
    resp = client.get(url)
    assert_template_response(resp, "meinberlin_mapideas/mapidea_moderate_form.html")


@pytest.mark.django_db
def test_initiator_has_access(client):
    anonymous, moderator, initiator, url = setup_mapidea_moderation()
    assert client.login(username=initiator.email, password="password")
    resp = client.get(url)
    assert_template_response(resp, "meinberlin_mapideas/mapidea_moderate_form.html")


@pytest.mark.django_db
def test_anonymount_has_no_access(client):
    anonymous, moderator, initiator, url = setup_mapidea_moderation()
    resp = client.get(url, follow=True)
    assert_template_response(resp, "account/login.html")


def setup_group_mapidea_moderation(group_factory, user_factory):
    phase, module, project, item = setup_phase(
        PhaseFactory, MapIdeaFactory, phases.FeedbackPhase
    )
    project, _, group_member_in_project, group_member_out = setup_group_members(
        project, group_factory, user_factory
    )
    with freeze_phase(phase):
        url = reverse(
            "meinberlin_mapideas:mapidea-moderate",
            kwargs={"pk": item.pk, "year": item.created.year},
        )
    return group_member_in_project, group_member_out, url


@pytest.mark.django_db
def test_group_member_in_project_has_access(client, group_factory, user_factory):
    member, _, url = setup_group_mapidea_moderation(group_factory, user_factory)
    assert client.login(username=member.email, password="password")
    resp = client.get(url)
    assert_template_response(resp, "meinberlin_mapideas/mapidea_moderate_form.html")


@pytest.mark.django_db
def test_group_member_outside_project_has_no_access(
    client, group_factory, user_factory
):
    _, member, url = setup_group_mapidea_moderation(group_factory, user_factory)
    assert client.login(username=member.email, password="password")
    resp = client.get(url)
    assert resp.status_code == 403
