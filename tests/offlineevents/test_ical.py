from datetime import datetime
from urllib.parse import parse_qs
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

import pytest
from django.contrib.messages import get_messages
from django.urls import reverse
from django.utils.http import content_disposition_header
from django.utils.translation import gettext

from adhocracy4.projects.enums import Access
from adhocracy4.test.helpers import setup_phase
from meinberlin.apps.offlineevents import ical
from meinberlin.apps.offlineevents.phases import OfflineEventPhase

BERLIN = ZoneInfo("Europe/Berlin")


def get_event_url(item):
    return reverse("meinberlin_offlineevents:offlineevent-ical", kwargs={"pk": item.pk})


@pytest.fixture
def event(phase_factory, offline_event_item_factory):
    phase, module, project, item = setup_phase(
        phase_factory, offline_event_item_factory, OfflineEventPhase
    )
    return item


@pytest.mark.django_db
def test_ical_view_returns_calendar_file(client, event):
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)
    event.name = "Öffentliche Werkstatt"
    event.save()

    response = client.get(get_event_url(event))

    assert response.status_code == 200
    assert response["Content-Type"] == "text/calendar; charset=utf-8"
    assert "no-cache" in response["Cache-Control"]
    assert response["Content-Disposition"] == content_disposition_header(
        True, "öffentliche-werkstatt.ics"
    )

    content = response.content.decode("utf-8")
    assert "BEGIN:VCALENDAR" in content
    assert "VERSION:2.0" in content
    assert "BEGIN:VEVENT" in content
    assert "SUMMARY:Öffentliche Werkstatt" in content
    assert f"UID:offlineevent-{event.pk}@testserver" in content
    assert f"URL:http://testserver{event.get_absolute_url()}" in content


@pytest.mark.django_db
def test_ical_view_converts_time_to_utc(client, event):
    # Summer time in Berlin is UTC+2.
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)
    event.save()
    content = client.get(get_event_url(event)).content.decode("utf-8")
    assert "DTSTART:20240701T160000Z" in content
    assert "DTEND:20240701T170000Z" in content

    # Winter time in Berlin is UTC+1.
    event.event_date = datetime(2024, 1, 15, 18, 0, tzinfo=BERLIN)
    event.save()
    content = client.get(get_event_url(event)).content.decode("utf-8")
    assert "DTSTART:20240115T170000Z" in content


@pytest.mark.django_db
def test_ical_view_handles_past_events(client, event):
    event.event_date = datetime(2013, 1, 2, 12, 0, tzinfo=BERLIN)
    event.save()

    response = client.get(get_event_url(event))

    assert response.status_code == 200


@pytest.mark.django_db
def test_ical_view_inline_disposition(client, event):
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)
    event.save()

    response = client.get(get_event_url(event) + "?inline=1")

    assert response.status_code == 200
    assert response["Content-Disposition"].startswith("inline;")


@pytest.mark.django_db
def test_ical_view_without_date_redirects_with_message(client, event):
    event.event_date = None
    event.save()

    response = client.get(get_event_url(event))

    assert response.status_code == 302
    assert response.url == event.get_absolute_url()
    expected = gettext("The calendar file could not be created. Please try again.")
    assert [str(message) for message in get_messages(response.wsgi_request)] == [
        expected
    ]


@pytest.mark.django_db
def test_ical_view_error_redirects_with_message(client, event, monkeypatch):
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)
    event.save()

    def fail(*args, **kwargs):
        raise ValueError("broken")

    monkeypatch.setattr(ical, "build_event_ical", fail)

    response = client.get(get_event_url(event))

    assert response.status_code == 302
    assert response.url == event.get_absolute_url()
    expected = gettext("The calendar file could not be created. Please try again.")
    assert [str(message) for message in get_messages(response.wsgi_request)] == [
        expected
    ]


@pytest.mark.django_db
def test_ical_view_requires_permission(client, event):
    event.module.project.access = Access.PRIVATE
    event.module.project.save()

    response = client.get(get_event_url(event))

    assert response.status_code == 302


@pytest.mark.django_db
def test_ical_view_draft_module_is_not_public(client, event):
    event.module.is_draft = True
    event.module.save()

    response = client.get(get_event_url(event))

    assert response.status_code == 302


@pytest.mark.django_db
def test_ical_view_draft_module_for_initiator(client, event):
    event.module.is_draft = True
    event.module.save()
    initiator = event.module.project.organisation.initiators.first()
    client.login(username=initiator.email, password="password")

    response = client.get(get_event_url(event))

    assert response.status_code == 200


@pytest.mark.django_db
def test_ical_escapes_special_characters(event):
    event.name = "Werkstatt, Ideen; Café"
    event.description = "<p>Geheime Beschreibung</p>"
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    content = ical.build_event_ical(event, "http://testserver/event/")

    assert "SUMMARY:Werkstatt\\, Ideen\\; Café" in content
    assert "\n" not in content.replace("\r\n", "")


@pytest.mark.django_db
def test_ical_description_contains_only_event_link(event):
    event.name = "Werkstatt"
    event.description = (
        "<p>Einleitung</p>"
        "<ul><li>Punkt eins</li><li>Punkt zwei</li></ul>"
        "<ol><li>Erster Schritt</li><li>Zweiter Schritt</li></ol>"
    )
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    content = ical.build_event_ical(event, "http://testserver/event/")
    unfolded = content.replace("\r\n ", "")

    assert "DESCRIPTION:http://testserver/event/" in unfolded
    assert "Einleitung" not in unfolded
    assert "Punkt eins" not in unfolded
    assert "Erster Schritt" not in unfolded


@pytest.mark.django_db
def test_ical_folds_long_lines(event):
    event.name = ("Ümlaute und Sonderzeichen " * 4).strip()
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    content = ical.build_event_ical(event, "http://testserver/event/")

    for line in content.split("\r\n"):
        assert len(line.encode("utf-8")) <= 75

    # Folded continuation lines start with a space.
    assert "\r\n " in content
    # Unfolding restores the original text without breaking umlauts.
    unfolded = content.replace("\r\n ", "")
    assert event.name.strip() in unfolded


@pytest.mark.django_db
def test_ical_summary_falls_back_to_module_name(event):
    event.name = ""
    event.module.name = "Werkstatt Gemeinschaftsgarten"
    event.module.save()
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    content = ical.build_event_ical(event, "http://testserver/event/")

    assert "SUMMARY:Werkstatt Gemeinschaftsgarten" in content


@pytest.mark.django_db
def test_ical_summary_falls_back_to_default_title(event):
    event.name = ""
    event.module.name = ""
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    content = ical.build_event_ical(event, "http://testserver/event/")

    assert f"SUMMARY:{gettext('Event')}" in content


@pytest.mark.django_db
def test_ical_filename_falls_back_to_module_name(event):
    event.name = ""
    event.module.name = "Werkstatt Gemeinschaftsgarten"
    event.module.save()

    assert ical.ical_filename(event) == "werkstatt-gemeinschaftsgarten.ics"


@pytest.mark.django_db
def test_ical_filename_fallback(event):
    event.name = ""
    event.module.name = ""

    assert ical.ical_filename(event).endswith(".ics")


@pytest.mark.django_db
def test_google_calendar_url(event):
    event.name = "Werkstatt"
    event.description = "<p>Beschreibung</p>"
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    url = ical.google_calendar_url(event, "http://testserver/event/")

    parts = urlparse(url)
    params = parse_qs(parts.query)
    assert parts.netloc == "calendar.google.com"
    assert params["text"] == ["Werkstatt"]
    assert params["dates"] == ["20240701T160000Z/20240701T170000Z"]
    assert params["ctz"] == ["Europe/Berlin"]
    assert params["details"] == ["http://testserver/event/"]


@pytest.mark.django_db
def test_outlook_calendar_url(event):
    event.name = "Werkstatt"
    event.description = "<p>Beschreibung</p>"
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)

    url = ical.outlook_calendar_url(event, "http://testserver/event/")

    parts = urlparse(url)
    params = parse_qs(parts.query)
    assert parts.netloc == "outlook.live.com"
    assert params["subject"] == ["Werkstatt"]
    assert params["startdt"] == ["2024-07-01T16:00:00Z"]
    assert params["enddt"] == ["2024-07-01T17:00:00Z"]
    assert params["body"] == ["http://testserver/event/"]


@pytest.mark.django_db
def test_event_page_contains_calendar_button(client, event):
    event.name = "Öffentliche Werkstatt"
    event.event_date = datetime(2024, 7, 1, 18, 0, tzinfo=BERLIN)
    event.save()

    response = client.get(
        reverse("module-detail", kwargs={"module_slug": event.module.slug})
    )

    assert response.status_code == 200
    content = response.content.decode("utf-8")
    assert f'href="{get_event_url(event)}"' in content
    assert "event-calendar__label" in content
    assert "event-calendar__icon" in content
    assert "calendar-days" in content
    assert "download" in content
    assert gettext("Event type") in content
    assert gettext("Date and time") in content
    assert "18:00 Uhr" in content
    assert (
        f'aria-label="{gettext("Add to calendar")}: Öffentliche Werkstatt"' in content
    )
    assert 'aria-expanded="false"' in content
    assert "event-calendar-menu" in content
    assert gettext("Apple Calendar") in content
    assert gettext("Google Calendar") in content
    assert gettext("Calendar file (.ics)") in content
    assert "calendar.google.com/calendar/render" in content
    assert "outlook.live.com/calendar/0/deeplink/compose" in content
    assert 'target="_blank"' in content
    assert 'rel="noopener noreferrer"' in content


@pytest.mark.django_db
def test_event_page_shows_calendar_button_for_past_events(client, event):
    event.event_date = datetime(2013, 1, 2, 12, 0, tzinfo=BERLIN)
    event.save()

    response = client.get(
        reverse("module-detail", kwargs={"module_slug": event.module.slug})
    )

    assert response.status_code == 200
    assert get_event_url(event) in response.content.decode("utf-8")


@pytest.mark.django_db
def test_event_page_hides_calendar_button_without_date(client, event):
    event.event_date = None
    event.save()

    response = client.get(
        reverse("module-detail", kwargs={"module_slug": event.module.slug})
    )

    assert response.status_code == 200
    assert get_event_url(event) not in response.content.decode("utf-8")
