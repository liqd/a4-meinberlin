from django.db import transaction

from .models import ProjectStatus
from .models import SearchProfile

KIEZ_NOTIFICATION_STATUSES = (
    ProjectStatus.STATUS_ONGOING,
    ProjectStatus.STATUS_FUTURE,
)


def _get_notification_statuses():
    statuses = []
    for status in KIEZ_NOTIFICATION_STATUSES:
        project_status = ProjectStatus.objects.filter(status=status).first()
        if project_status is None:
            project_status = ProjectStatus.objects.create(status=status)
        statuses.append(project_status)
    return statuses


def _matches_kiez_notification_params(search_profile, kiezradar):
    kiezradars = list(search_profile.kiezradars.all())
    if len(kiezradars) != 1 or kiezradars[0].pk != kiezradar.pk:
        return False

    if (
        search_profile.query_id is not None
        or search_profile.plans_only
        or search_profile.disabled
    ):
        return False

    if (
        search_profile.topics.exists()
        or search_profile.organisations.exists()
        or search_profile.districts.exists()
        or search_profile.project_types.exists()
    ):
        return False

    statuses = set(search_profile.status.values_list("status", flat=True))
    return statuses == set(KIEZ_NOTIFICATION_STATUSES)


def find_identical_search_profiles(kiezradar):
    """Return user-created search profiles matching the Kiez parameters."""
    search_profiles = SearchProfile.objects.filter(
        creator_id=kiezradar.creator_id,
        source_kiezradar__isnull=True,
    ).prefetch_related(
        "kiezradars",
        "topics",
        "organisations",
        "districts",
        "project_types",
    )
    return [
        search_profile
        for search_profile in search_profiles
        if _matches_kiez_notification_params(search_profile, kiezradar)
    ]


def find_identical_search_profile(kiezradar):
    search_profiles = find_identical_search_profiles(kiezradar)
    return search_profiles[0] if search_profiles else None


def get_kiez_notification_search_profile(kiezradar):
    """Return the saved search that represents the Kiez notifications."""
    linked_profile = SearchProfile.objects.filter(source_kiezradar=kiezradar).first()
    if linked_profile is not None:
        return linked_profile
    return find_identical_search_profile(kiezradar)


def has_kiez_notifications(kiezradar):
    search_profile = get_kiez_notification_search_profile(kiezradar)
    return search_profile is not None and search_profile.notification


def _apply_kiez_notification_params(search_profile, kiezradar):
    search_profile.query = None
    search_profile.plans_only = False
    search_profile.disabled = False
    search_profile.notification = True
    search_profile.source_kiezradar = kiezradar
    search_profile.save()
    search_profile.kiezradars.set([kiezradar])
    search_profile.status.set(_get_notification_statuses())
    search_profile.topics.clear()
    search_profile.organisations.clear()
    search_profile.districts.clear()
    search_profile.project_types.clear()


@transaction.atomic
def enable_kiez_notifications(kiezradar):
    search_profile = get_kiez_notification_search_profile(kiezradar)
    if search_profile is None:
        search_profile = SearchProfile(
            creator=kiezradar.creator,
            name=kiezradar.name,
            notification=True,
            plans_only=False,
            disabled=False,
            kiez_notification_created=True,
        )
    _apply_kiez_notification_params(search_profile, kiezradar)
    return search_profile


@transaction.atomic
def disable_kiez_notifications(kiezradar):
    linked_profile = SearchProfile.objects.filter(source_kiezradar=kiezradar).first()
    if linked_profile is not None:
        if linked_profile.kiez_notification_created:
            linked_profile.delete()
        else:
            linked_profile.notification = False
            linked_profile.save(update_fields=["notification"])

    for identical_profile in find_identical_search_profiles(kiezradar):
        if identical_profile.notification:
            identical_profile.notification = False
            identical_profile.save(update_fields=["notification"])


def delete_kiez_notifications(kiezradar):
    """Delete automatically created search profiles for a Kiez."""
    SearchProfile.objects.filter(
        source_kiezradar=kiezradar,
        kiez_notification_created=True,
    ).delete()


def set_kiez_notifications(kiezradar, enabled):
    if enabled:
        return enable_kiez_notifications(kiezradar)
    disable_kiez_notifications(kiezradar)
    return None


def rename_linked_search_profile(kiezradar):
    """Keep the name of an automatically created saved search in sync."""
    search_profile = SearchProfile.objects.filter(
        source_kiezradar=kiezradar,
        kiez_notification_created=True,
    ).first()
    if search_profile is not None and search_profile.name != kiezradar.name:
        search_profile.name = kiezradar.name
        search_profile.save(update_fields=["name"])


def email_notifications_disabled(user):
    """Check whether the user disabled all e-mail notification settings."""
    from meinberlin.apps.notifications.models import NotificationSettings

    notification_settings = getattr(user, "notification_settings", None)
    if notification_settings is None:
        return False

    fields = [
        field
        for field in NotificationSettings.email_fields
        if field != "email_newsletter"
    ]
    return not any(getattr(notification_settings, field, False) for field in fields)
