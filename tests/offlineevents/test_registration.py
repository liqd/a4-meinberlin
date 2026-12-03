from datetime import timedelta

import pytest
from django.core import mail
from django.urls import reverse
from django.utils import timezone

from adhocracy4.registrations import services
from adhocracy4.registrations.models import EventChange
from adhocracy4.registrations.models import EventRegistration
from adhocracy4.registrations.models import EventSettings
from adhocracy4.registrations.tasks import send_registration_reminders


def create_future_event(phase_factory, offline_event_item_factory):
    event_date = timezone.now() + timedelta(days=10)
    phase = phase_factory(
        module__blueprint_type="OE",
        start_date=event_date,
        end_date=event_date + timedelta(hours=2),
    )
    module = phase.module
    offline_event_item_factory(module=module, event_date=event_date)
    return module


def enable_registration(module, max_participants=None):
    return EventSettings.objects.create(
        module=module,
        registration_enabled=True,
        max_participants=max_participants,
    )


@pytest.mark.django_db
def test_event_page_shows_registration_link(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    url = reverse("module-detail", kwargs={"module_slug": module.slug})

    response = client.get(url)

    assert response.status_code == 200
    assert response.context["registration_status"] == services.OPEN
    assert response.context["registration_url"] in response.content.decode()


@pytest.mark.django_db
def test_event_page_hides_registration_when_disabled(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    url = reverse("module-detail", kwargs={"module_slug": module.slug})

    response = client.get(url)

    assert response.status_code == 200
    assert response.context["registration_status"] == services.DISABLED


@pytest.mark.django_db
def test_event_page_shows_fully_booked(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module, max_participants=1)
    registration = services.register(module, "Jane", "jane@example.com")
    services.confirm(registration.confirm_token)
    url = reverse("module-detail", kwargs={"module_slug": module.slug})

    response = client.get(url)

    assert response.context["registration_status"] == services.FULL


@pytest.mark.django_db
def test_registration_form_and_submit(
    client,
    phase_factory,
    offline_event_item_factory,
    django_capture_on_commit_callbacks,
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    url = reverse("a4registrations:register", kwargs={"module_slug": module.slug})

    response = client.get(url)
    assert response.status_code == 200

    with django_capture_on_commit_callbacks(execute=True):
        response = client.post(
            url,
            {
                "name": "Jane Doe",
                "email": "jane@example.com",
                "captcha": "testpass:abc123",
                "consent": "on",
            },
        )

    assert response.status_code == 302
    registration = EventRegistration.objects.get(module=module)
    assert registration.status == EventRegistration.PENDING
    assert len(mail.outbox) == 1
    assert registration.confirm_token in mail.outbox[0].body


@pytest.mark.django_db
def test_registration_without_captcha_is_rejected(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    url = reverse("a4registrations:register", kwargs={"module_slug": module.slug})

    response = client.post(
        url,
        {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "consent": "on",
        },
    )

    assert response.status_code == 200
    assert not EventRegistration.objects.filter(module=module).exists()
    assert "captcha" in response.context["form"].errors


@pytest.mark.django_db
def test_confirm_and_cancel_flow(
    client,
    phase_factory,
    offline_event_item_factory,
    django_capture_on_commit_callbacks,
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    registration = services.register(module, "Jane Doe", "jane@example.com")

    confirm_url = reverse(
        "a4registrations:confirm", kwargs={"token": registration.confirm_token}
    )
    with django_capture_on_commit_callbacks(execute=True):
        response = client.get(confirm_url)
    assert response.status_code == 200
    registration.refresh_from_db()
    assert registration.status == EventRegistration.CONFIRMED

    cancel_url = reverse(
        "a4registrations:cancel", kwargs={"token": registration.cancel_token}
    )
    with django_capture_on_commit_callbacks(execute=True):
        response = client.post(cancel_url)
    assert response.status_code == 200
    registration.refresh_from_db()
    assert registration.status == EventRegistration.CANCELLED


@pytest.mark.django_db
def test_dashboard_component_shows_settings_and_list(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    project = module.project
    enable_registration(module)
    registration = services.register(module, "Jane Doe", "jane@example.com")
    services.confirm(registration.confirm_token)
    initiator = project.organisation.initiators.first()
    url = reverse(
        "a4dashboard:offlineevent-registration",
        kwargs={"module_slug": module.slug},
    )
    client.login(username=initiator.email, password="password")

    response = client.get(url)

    assert response.status_code == 200
    assert response.context["confirmed_count"] == 1
    assert list(response.context["registrations"]) == [registration]
    assert "jane@example.com" in response.content.decode()


@pytest.mark.django_db
def test_dashboard_component_updates_settings(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    project = module.project
    initiator = project.organisation.initiators.first()
    url = reverse(
        "a4dashboard:offlineevent-registration",
        kwargs={"module_slug": module.slug},
    )
    client.login(username=initiator.email, password="password")

    response = client.post(
        url,
        {
            "registration_enabled": "on",
            "limit": "limited",
            "max_participants": "5",
        },
    )

    assert response.status_code == 302
    settings = EventSettings.objects.get(module=module)
    assert settings.registration_enabled is True
    assert settings.max_participants == 5


@pytest.mark.django_db
def test_dashboard_component_can_set_unlimited(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    project = module.project
    initiator = project.organisation.initiators.first()
    url = reverse(
        "a4dashboard:offlineevent-registration",
        kwargs={"module_slug": module.slug},
    )
    client.login(username=initiator.email, password="password")

    response = client.post(
        url,
        {
            "registration_enabled": "on",
            "limit": "unlimited",
            "max_participants": "5",
        },
    )

    assert response.status_code == 302
    settings = EventSettings.objects.get(module=module)
    assert settings.registration_enabled is True
    assert settings.max_participants is None


@pytest.mark.django_db
def test_dashboard_component_keeps_limit_when_disabling(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    project = module.project
    settings = enable_registration(module, max_participants=5)
    registration = services.register(module, "Jane Doe", "jane@example.com")
    services.confirm(registration.confirm_token)
    initiator = project.organisation.initiators.first()
    url = reverse(
        "a4dashboard:offlineevent-registration",
        kwargs={"module_slug": module.slug},
    )
    client.login(username=initiator.email, password="password")

    response = client.post(url, {})

    assert response.status_code == 302
    settings.refresh_from_db()
    assert settings.registration_enabled is False
    assert settings.max_participants == 5


@pytest.mark.django_db
def test_dashboard_component_filters_registrations(
    client, phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    project = module.project
    enable_registration(module)
    anna = services.register(module, "Anna Beispiel", "anna@example.com")
    services.confirm(anna.confirm_token)
    bernd = services.register(module, "Bernd Beispiel", "bernd@example.com")
    services.confirm(bernd.confirm_token)
    initiator = project.organisation.initiators.first()
    url = reverse(
        "a4dashboard:offlineevent-registration",
        kwargs={"module_slug": module.slug},
    )
    client.login(username=initiator.email, password="password")

    response = client.get(url, {"q": "anna"})

    assert response.status_code == 200
    assert list(response.context["registrations"]) == [anna]
    assert response.context["confirmed_count"] == 2


@pytest.mark.django_db
def test_dashboard_csv_export(client, phase_factory, offline_event_item_factory):
    module = create_future_event(phase_factory, offline_event_item_factory)
    project = module.project
    enable_registration(module)
    confirmed = services.register(module, "Jane Doe", "jane@example.com")
    services.confirm(confirmed.confirm_token)
    pending = services.register(module, "John Doe", "john@example.com")
    initiator = project.organisation.initiators.first()
    url = reverse(
        "a4dashboard:offlineevent-registration-export",
        kwargs={"module_slug": module.slug},
    )
    client.login(username=initiator.email, password="password")

    response = client.get(url)

    assert response.status_code == 200
    assert response["Content-Type"].startswith("text/csv")
    content = response.content.decode("utf-8")
    assert "Jane Doe" in content
    assert "jane@example.com" in content
    assert "John Doe" not in content
    assert pending.email not in content


@pytest.mark.django_db
def test_changing_event_date_records_change(phase_factory, offline_event_item_factory):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    registration = services.register(module, "Jane", "jane@example.com")
    services.confirm(registration.confirm_token)
    item = module.item_set.first()

    item.event_date = item.event_date + timedelta(hours=2)
    item.save()

    change = EventChange.objects.get(module=module)
    assert change.changes[0]["field"] == "event_date"
    assert change.due_at > timezone.now()


@pytest.mark.django_db
def test_repeated_event_date_changes_are_batched(
    phase_factory, offline_event_item_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    registration = services.register(module, "Jane", "jane@example.com")
    services.confirm(registration.confirm_token)
    item = module.item_set.first()

    item.event_date = item.event_date + timedelta(hours=2)
    item.save()
    item.event_date = item.event_date + timedelta(hours=2)
    item.save()

    change = EventChange.objects.get(module=module)
    assert len(change.changes) == 1


@pytest.mark.django_db
def test_deleting_event_informs_confirmed_participants(
    phase_factory, offline_event_item_factory, django_capture_on_commit_callbacks
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    confirmed = services.register(module, "Jane", "jane@example.com")
    services.confirm(confirmed.confirm_token)
    services.register(module, "John", "john@example.com")
    mail.outbox.clear()

    with django_capture_on_commit_callbacks(execute=True):
        module.delete()

    assert len(mail.outbox) == 1
    assert mail.outbox[0].to == ["jane@example.com"]
    assert module.name in mail.outbox[0].subject


@pytest.mark.django_db
def test_logged_in_user_gets_prefilled_form(
    client, phase_factory, offline_event_item_factory, user_factory
):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    user = user_factory(username="jane", email="jane@example.com")
    client.force_login(user)
    url = reverse("a4registrations:register", kwargs={"module_slug": module.slug})

    response = client.get(url)

    assert response.status_code == 200
    assert response.context["form"].initial["name"] == "jane"
    assert response.context["form"].initial["email"] == "jane@example.com"


@pytest.mark.django_db
def test_clearing_event_date_records_change(phase_factory, offline_event_item_factory):
    module = create_future_event(phase_factory, offline_event_item_factory)
    enable_registration(module)
    registration = services.register(module, "Jane", "jane@example.com")
    services.confirm(registration.confirm_token)
    item = module.item_set.first()

    item.event_date = None
    item.save()

    change = EventChange.objects.get(module=module)
    assert change.changes[0]["field"] == "event_date"
    assert change.changes[0]["new"] is None


@pytest.mark.django_db
def test_reminder_task_sends_to_confirmed_participants(
    phase_factory, offline_event_item_factory
):
    event_date = timezone.now() + timedelta(hours=40)
    phase = phase_factory(
        module__blueprint_type="OE",
        start_date=event_date,
        end_date=event_date + timedelta(hours=2),
    )
    module = phase.module
    offline_event_item_factory(module=module, event_date=event_date)
    enable_registration(module)
    registration = services.register(module, "Jane", "jane@example.com")
    services.confirm(registration.confirm_token)
    EventRegistration.objects.filter(pk=registration.pk).update(
        confirmed_at=timezone.now() - timedelta(hours=10)
    )
    mail.outbox.clear()

    send_registration_reminders()

    assert len(mail.outbox) == 1
    assert mail.outbox[0].to == ["jane@example.com"]
