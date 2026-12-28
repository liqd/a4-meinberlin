import pytest
from django.urls import reverse

from meinberlin.apps.kiezradar.models import KiezRadar
from meinberlin.apps.kiezradar.models import ProjectStatus
from meinberlin.apps.kiezradar.models import SearchProfile


def _matching_search_profile(
    user, kiezradar, search_profile_factory, notification=True
):
    statuses = ProjectStatus.objects.filter(
        status__in=[
            ProjectStatus.STATUS_ONGOING,
            ProjectStatus.STATUS_FUTURE,
        ]
    )
    search_profile = search_profile_factory(creator=user, notification=notification)
    search_profile.kiezradars.add(kiezradar)
    search_profile.status.add(*statuses)
    return search_profile


@pytest.mark.django_db
def test_anonymous_user_cannot_create_kiezradar(apiclient, geojson_point_str):
    payload = {"name": "Test Search Profile", "point": geojson_point_str, "radius": 500}

    url = reverse("kiezradar-list")
    response = apiclient.post(url, payload, format="json")

    assert response.status_code == 403


@pytest.mark.django_db
def test_user_can_create_kiezradar(user, apiclient, geos_point, geojson_point_str):
    payload = {"name": "My Kiez", "point": geojson_point_str, "radius": 600}
    apiclient.force_authenticate(user)
    url = reverse("kiezradar-list")
    response = apiclient.post(url, payload, format="json")

    assert response.status_code == 201
    assert KiezRadar.objects.count() == 1
    kiezradar = KiezRadar.objects.first()
    assert kiezradar.name == payload["name"]
    assert kiezradar.point.equals(geos_point)


@pytest.mark.django_db
def test_user_can_create_kiezradar_with_geo_data_as_dict(
    user, apiclient, geos_point, geojson_point
):
    payload = {"name": "My Kiez", "point": geojson_point, "radius": 600}
    apiclient.force_authenticate(user)
    url = reverse("kiezradar-list")
    response = apiclient.post(url, payload, format="json")

    assert response.status_code == 201
    assert KiezRadar.objects.count() == 1
    kiezradar = KiezRadar.objects.first()
    assert kiezradar.name == payload["name"]
    assert kiezradar.point.equals(geos_point)


@pytest.mark.django_db
def test_user_cannot_create_kiezradar_smaller_500(
    user, apiclient, geojson_point, geojson_point_str
):
    payload = {"name": "Too small Kiez", "point": geojson_point_str, "radius": 400}
    apiclient.force_authenticate(user)
    url = reverse("kiezradar-list")
    response = apiclient.post(url, payload, format="json")

    assert response.status_code == 400
    assert response.data["radius"]


@pytest.mark.django_db
def test_user_cannot_create_kiezradar_bigger_3000(
    user, apiclient, geojson_point, geojson_point_str
):
    payload = {"name": "Too big Kiez", "point": geojson_point_str, "radius": 3001}
    apiclient.force_authenticate(user)
    url = reverse("kiezradar-list")
    response = apiclient.post(url, payload, format="json")

    assert response.status_code == 400
    assert response.data["radius"]


@pytest.mark.django_db
def test_user_cannot_update_other_users_kiezradar(
    user, apiclient, geojson_point_str, kiez_radar_factory
):
    kiezradar = kiez_radar_factory()
    assert user != kiezradar.creator

    payload = {"name": "My Kiezradar", "point": geojson_point_str, "radius": 600}
    apiclient.force_authenticate(user)
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    response = apiclient.patch(url, data=payload, format="json")

    assert response.status_code == 404

    response = apiclient.put(url, data=payload, format="json")
    assert response.status_code == 404


@pytest.mark.django_db
def test_user_can_update_kiezradar(
    apiclient, geos_point, geojson_point_str, kiez_radar_factory
):
    kiezradars = kiez_radar_factory.create_batch(size=5)

    payload = {"name": "My Kiezradar", "point": geojson_point_str, "radius": 600}
    apiclient.force_authenticate(kiezradars[0].creator)
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradars[0].id})
    response = apiclient.patch(url, data=payload, format="json")

    assert response.status_code == 200
    assert KiezRadar.objects.count() == 5
    kiezradar = KiezRadar.objects.first()
    assert kiezradar.name == payload["name"]
    assert kiezradar.point.equals(geos_point)


@pytest.mark.django_db
def test_user_can_only_list_their_kiezradars(user, apiclient, kiez_radar_factory):
    kiezradar = kiez_radar_factory()
    assert KiezRadar.objects.count() == 1

    apiclient.force_authenticate(user)
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    response = apiclient.get(url, format="json")
    assert response.status_code == 404


@pytest.mark.django_db
def test_user_cannot_see_other_users_kiezradar(user, apiclient, kiez_radar_factory):
    kiez_radar_factory()
    assert KiezRadar.objects.count() == 1

    apiclient.force_authenticate(user)
    url = reverse("kiezradar-list")
    response = apiclient.get(url, format="json")
    assert response.status_code == 200
    assert len(response.data) == 0

    kiezradar = kiez_radar_factory(creator=user)
    assert KiezRadar.objects.count() == 2

    response = apiclient.get(url, format="json")
    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]["name"] == kiezradar.name


@pytest.mark.django_db
def test_create_kiezradar_with_notifications_creates_saved_search(
    user, apiclient, geojson_point_str
):
    apiclient.force_authenticate(user)
    payload = {
        "name": "My Kiez",
        "point": geojson_point_str,
        "radius": 600,
        "notifications": True,
    }

    response = apiclient.post(reverse("kiezradar-list"), payload, format="json")

    assert response.status_code == 201
    assert response.data["notifications_enabled"] is True
    kiezradar = KiezRadar.objects.get()
    search_profile = SearchProfile.objects.get()
    assert search_profile.creator == user
    assert search_profile.source_kiezradar == kiezradar
    assert search_profile.notification is True
    assert search_profile.plans_only is False
    assert search_profile.disabled is False
    assert search_profile.query is None
    assert list(search_profile.kiezradars.all()) == [kiezradar]
    assert not search_profile.topics.exists()
    assert not search_profile.organisations.exists()
    assert not search_profile.districts.exists()
    assert not search_profile.project_types.exists()
    assert set(search_profile.status.values_list("status", flat=True)) == {
        ProjectStatus.STATUS_ONGOING,
        ProjectStatus.STATUS_FUTURE,
    }


@pytest.mark.django_db
def test_create_kiezradar_without_notifications_creates_no_saved_search(
    user, apiclient, geojson_point_str
):
    apiclient.force_authenticate(user)
    payload = {
        "name": "My Kiez",
        "point": geojson_point_str,
        "radius": 600,
        "notifications": False,
    }

    response = apiclient.post(reverse("kiezradar-list"), payload, format="json")

    assert response.status_code == 201
    assert response.data["notifications_enabled"] is False
    assert SearchProfile.objects.count() == 0


@pytest.mark.django_db
def test_toggle_notifications_for_kiezradar(user, apiclient, kiez_radar_factory):
    apiclient.force_authenticate(user)
    kiezradar = kiez_radar_factory(creator=user)
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})

    response = apiclient.patch(url, {"notifications": True}, format="json")

    assert response.status_code == 200
    assert response.data["notifications_enabled"] is True
    assert SearchProfile.objects.count() == 1
    search_profile = SearchProfile.objects.get()
    assert search_profile.source_kiezradar == kiezradar

    response = apiclient.patch(url, {"notifications": False}, format="json")

    assert response.status_code == 200
    assert response.data["notifications_enabled"] is False
    assert SearchProfile.objects.count() == 0


@pytest.mark.django_db
def test_identical_search_profile_is_reused_and_marked_as_kiez_search(
    user, apiclient, kiez_radar_factory, search_profile_factory
):
    apiclient.force_authenticate(user)
    kiezradar = kiez_radar_factory(creator=user)
    search_profile = _matching_search_profile(user, kiezradar, search_profile_factory)

    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    response = apiclient.get(url, format="json")

    assert response.data["notifications_enabled"] is True

    response = apiclient.patch(url, {"notifications": True}, format="json")

    assert response.status_code == 200
    assert SearchProfile.objects.count() == 1
    search_profile.refresh_from_db()
    assert search_profile.source_kiezradar == kiezradar
    assert search_profile.kiez_notification_created is False
    assert search_profile.notification is True


@pytest.mark.django_db
def test_toggling_off_preserves_adopted_search_profile(
    user, apiclient, kiez_radar_factory, search_profile_factory
):
    apiclient.force_authenticate(user)
    kiezradar = kiez_radar_factory(creator=user)
    search_profile = _matching_search_profile(user, kiezradar, search_profile_factory)
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})

    apiclient.patch(url, {"notifications": True}, format="json")
    response = apiclient.patch(url, {"notifications": False}, format="json")

    assert response.status_code == 200
    assert response.data["notifications_enabled"] is False
    assert SearchProfile.objects.count() == 1
    search_profile.refresh_from_db()
    assert search_profile.source_kiezradar == kiezradar
    assert search_profile.notification is False

    response = apiclient.patch(url, {"notifications": True}, format="json")

    assert response.status_code == 200
    assert SearchProfile.objects.count() == 1
    search_profile.refresh_from_db()
    assert search_profile.notification is True


@pytest.mark.django_db
def test_deleting_kiezradar_keeps_adopted_search_profile(
    user, apiclient, kiez_radar_factory, search_profile_factory
):
    apiclient.force_authenticate(user)
    kiezradar = kiez_radar_factory(creator=user)
    search_profile = _matching_search_profile(user, kiezradar, search_profile_factory)
    apiclient.patch(
        reverse("kiezradar-detail", kwargs={"pk": kiezradar.id}),
        {"notifications": True},
        format="json",
    )

    response = apiclient.delete(
        reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    )

    assert response.status_code == 204
    search_profile.refresh_from_db()
    assert search_profile.source_kiezradar is None


@pytest.mark.django_db
def test_deleting_kiezradar_deletes_its_saved_search(
    user, apiclient, geojson_point_str
):
    apiclient.force_authenticate(user)
    payload = {
        "name": "My Kiez",
        "point": geojson_point_str,
        "radius": 600,
        "notifications": True,
    }
    response = apiclient.post(reverse("kiezradar-list"), payload, format="json")
    kiezradar = KiezRadar.objects.get(pk=response.data["id"])
    assert SearchProfile.objects.count() == 1

    response = apiclient.delete(
        reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    )

    assert response.status_code == 204
    assert SearchProfile.objects.count() == 0


@pytest.mark.django_db
def test_deleting_saved_search_disables_kiez_notifications(
    user, apiclient, kiez_radar_factory
):
    apiclient.force_authenticate(user)
    kiezradar = kiez_radar_factory(creator=user)
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    apiclient.patch(url, {"notifications": True}, format="json")
    SearchProfile.objects.get().delete()

    response = apiclient.get(url, format="json")

    assert response.status_code == 200
    assert response.data["notifications_enabled"] is False


@pytest.mark.django_db
def test_kiezradar_rename_updates_linked_saved_search(
    user, apiclient, kiez_radar_factory
):
    apiclient.force_authenticate(user)
    kiezradar = kiez_radar_factory(creator=user, name="Old name")
    url = reverse("kiezradar-detail", kwargs={"pk": kiezradar.id})
    apiclient.patch(url, {"notifications": True}, format="json")

    response = apiclient.patch(url, {"name": "New name"}, format="json")

    assert response.status_code == 200
    search_profile = SearchProfile.objects.get()
    assert search_profile.name == "New name"


@pytest.mark.django_db
def test_toggling_off_disables_identical_user_search(
    user, apiclient, geojson_point_str, search_profile_factory
):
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
    kiezradar = KiezRadar.objects.get(pk=response.data["id"])
    automatic_profile = SearchProfile.objects.get(source_kiezradar=kiezradar)
    identical_profile = _matching_search_profile(
        user, kiezradar, search_profile_factory
    )

    response = apiclient.patch(
        reverse("kiezradar-detail", kwargs={"pk": kiezradar.id}),
        {"notifications": False},
        format="json",
    )

    assert response.status_code == 200
    assert response.data["notifications_enabled"] is False
    assert not SearchProfile.objects.filter(pk=automatic_profile.pk).exists()
    identical_profile.refresh_from_db()
    assert identical_profile.notification is False
