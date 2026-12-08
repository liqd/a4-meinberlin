import json
from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from meinberlin.test.factories.kiezradar import SearchProfileFactory
from meinberlin.test.helpers import GuestUserCreator


def get_banner_flag(response):
    return json.loads(response.context["show_save_search_banner"])


@pytest.mark.django_db
def test_banner_enabled_for_user_without_saved_search(client, user):
    client.force_login(user)

    url = reverse("meinberlin_plans:plan-list")
    response = client.get(url)

    assert response.status_code == 200
    assert get_banner_flag(response) is True


@pytest.mark.django_db
def test_banner_disabled_within_30_days(client, user):
    user.last_save_search_banner_shown_at = timezone.now() - timedelta(days=29)
    user.save(update_fields=["last_save_search_banner_shown_at"])
    client.force_login(user)

    url = reverse("meinberlin_plans:plan-list")
    response = client.get(url)

    assert get_banner_flag(response) is False


@pytest.mark.django_db
def test_banner_enabled_after_30_days(client, user):
    user.last_save_search_banner_shown_at = timezone.now() - timedelta(days=31)
    user.save(update_fields=["last_save_search_banner_shown_at"])
    client.force_login(user)

    url = reverse("meinberlin_plans:plan-list")
    response = client.get(url)

    assert get_banner_flag(response) is True


@pytest.mark.django_db
def test_banner_disabled_when_user_has_search_profile(client, user):
    SearchProfileFactory(creator=user)
    client.force_login(user)

    url = reverse("meinberlin_plans:plan-list")
    response = client.get(url)

    assert get_banner_flag(response) is False


@pytest.mark.django_db
def test_banner_disabled_for_anonymous_user(client):
    url = reverse("meinberlin_plans:plan-list")
    response = client.get(url)

    assert response.status_code == 200
    assert get_banner_flag(response) is False


@pytest.mark.django_db
def test_banner_disabled_for_guest_user(client):
    guest = GuestUserCreator().create_guest_user()
    client.force_login(guest)

    url = reverse("meinberlin_plans:plan-list")
    response = client.get(url)

    assert get_banner_flag(response) is False
