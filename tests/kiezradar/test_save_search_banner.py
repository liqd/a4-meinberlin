from datetime import timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from meinberlin.test.helpers import GuestUserCreator


@pytest.mark.django_db
def test_anonymous_user_cannot_mark_banner_as_shown(apiclient):
    url = reverse("save-search-banner-mark-shown")
    response = apiclient.post(url, {}, format="json")

    assert response.status_code == 403


@pytest.mark.django_db
def test_mark_sets_timestamp(apiclient, user):
    assert user.last_save_search_banner_shown_at is None
    apiclient.force_authenticate(user)

    url = reverse("save-search-banner-mark-shown")
    response = apiclient.post(url, {}, format="json")

    assert response.status_code == 200
    assert response.json() == {"claimed": True}
    user.refresh_from_db()
    assert user.last_save_search_banner_shown_at is not None


@pytest.mark.django_db
def test_mark_only_first_call_claims(apiclient, user):
    apiclient.force_authenticate(user)

    url = reverse("save-search-banner-mark-shown")
    first_response = apiclient.post(url, {}, format="json")
    second_response = apiclient.post(url, {}, format="json")

    assert first_response.json() == {"claimed": True}
    assert second_response.json() == {"claimed": False}


@pytest.mark.django_db
def test_mark_does_not_extend_within_30_days(apiclient, user):
    last_shown = timezone.now() - timedelta(days=10)
    user.last_save_search_banner_shown_at = last_shown
    user.save(update_fields=["last_save_search_banner_shown_at"])
    apiclient.force_authenticate(user)

    url = reverse("save-search-banner-mark-shown")
    response = apiclient.post(url, {}, format="json")

    assert response.status_code == 200
    assert response.json() == {"claimed": False}
    user.refresh_from_db()
    assert user.last_save_search_banner_shown_at == last_shown


@pytest.mark.django_db
def test_mark_updates_after_30_days(apiclient, user):
    last_shown = timezone.now() - timedelta(days=31)
    user.last_save_search_banner_shown_at = last_shown
    user.save(update_fields=["last_save_search_banner_shown_at"])
    apiclient.force_authenticate(user)

    url = reverse("save-search-banner-mark-shown")
    response = apiclient.post(url, {}, format="json")

    assert response.status_code == 200
    assert response.json() == {"claimed": True}
    user.refresh_from_db()
    assert user.last_save_search_banner_shown_at > last_shown


@pytest.mark.django_db
def test_mark_skipped_when_user_has_search_profile(
    apiclient, user, search_profile_factory
):
    search_profile_factory(creator=user)
    apiclient.force_authenticate(user)

    url = reverse("save-search-banner-mark-shown")
    response = apiclient.post(url, {}, format="json")

    assert response.status_code == 200
    assert response.json() == {"claimed": False}
    user.refresh_from_db()
    assert user.last_save_search_banner_shown_at is None


@pytest.mark.django_db
def test_guest_user_is_not_marked(apiclient):
    guest = GuestUserCreator().create_guest_user()
    apiclient.force_authenticate(guest)

    url = reverse("save-search-banner-mark-shown")
    response = apiclient.post(url, {}, format="json")

    assert response.status_code == 200
    assert response.json() == {"claimed": False}
    guest.refresh_from_db()
    assert guest.last_save_search_banner_shown_at is None
