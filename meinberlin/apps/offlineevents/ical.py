"""iCalendar export for offline events (RFC 5545)."""

import re
from datetime import timedelta
from datetime import timezone as dt_timezone
from urllib.parse import urlencode
from urllib.parse import urlsplit

from django.conf import settings
from django.utils import timezone
from django.utils.text import slugify
from django.utils.translation import gettext

PRODID = "-//meinBerlin//Veranstaltungen//DE"
DEFAULT_DURATION = timedelta(hours=1)
MAX_LINE_OCTETS = 75
GOOGLE_CALENDAR_URL = "https://calendar.google.com/calendar/render"
OUTLOOK_CALENDAR_URL = "https://outlook.live.com/calendar/0/deeplink/compose"
CONTROL_CHARACTERS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def display_name(event):
    """Return the title of the event."""
    return event.name or event.module.name or ""


def escape_text(value):
    """Escape a value for use in an iCalendar TEXT property."""
    return (
        CONTROL_CHARACTERS.sub("", str(value))
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\n", "\\n")
    )


def fold_line(line):
    """Fold a content line so that no line exceeds 75 octets."""
    if len(line.encode("utf-8")) <= MAX_LINE_OCTETS:
        return line

    parts = []
    current = ""
    current_length = 0
    for char in line:
        char_length = len(char.encode("utf-8"))
        # Continuation lines start with a space which counts towards the limit.
        max_length = MAX_LINE_OCTETS if not parts else MAX_LINE_OCTETS - 1
        if current_length + char_length > max_length:
            parts.append(current)
            current = ""
            current_length = 0
        current += char
        current_length += char_length

    if current:
        parts.append(current)

    return "\r\n ".join(parts)


def format_datetime(value):
    """Format a datetime as UTC value, as expected by iCalendar."""
    if timezone.is_naive(value):
        value = timezone.make_aware(value, timezone.get_default_timezone())
    return value.astimezone(dt_timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def format_iso_datetime(value):
    """Format a datetime as ISO 8601 UTC value, as expected by Outlook."""
    if timezone.is_naive(value):
        value = timezone.make_aware(value, timezone.get_default_timezone())
    return value.astimezone(dt_timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def google_calendar_url(event, event_url):
    """Return a Google Calendar link that offers to add the event."""
    start = event.event_date
    end = start + DEFAULT_DURATION
    params = urlencode(
        {
            "action": "TEMPLATE",
            "text": display_name(event),
            "dates": f"{format_datetime(start)}/{format_datetime(end)}",
            "ctz": settings.TIME_ZONE,
            "details": event_url,
        }
    )
    return f"{GOOGLE_CALENDAR_URL}?{params}"


def outlook_calendar_url(event, event_url):
    """Return an Outlook link that offers to add the event.

    Times are sent as UTC so Outlook shows them correctly for accounts in
    other time zones.
    """
    start = event.event_date
    end = start + DEFAULT_DURATION
    params = urlencode(
        {
            "path": "/calendar/action/compose",
            "rru": "addevent",
            "subject": display_name(event),
            "startdt": format_iso_datetime(start),
            "enddt": format_iso_datetime(end),
            "body": event_url,
        }
    )
    return f"{OUTLOOK_CALENDAR_URL}?{params}"


def build_event_ical(event, event_url):
    """Build an iCalendar file containing a single event.

    The entry only contains title, start time and the link back to the event
    page, as required by the acceptance criteria.
    """
    start = event.event_date
    end = start + DEFAULT_DURATION
    domain = urlsplit(event_url).netloc or "meinberlin"

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        f"UID:offlineevent-{event.pk}@{domain}",
        f"DTSTAMP:{format_datetime(timezone.now())}",
        f"DTSTART:{format_datetime(start)}",
        f"DTEND:{format_datetime(end)}",
        f"SUMMARY:{escape_text(display_name(event))}",
        f"DESCRIPTION:{escape_text(event_url)}",
        f"URL:{event_url}",
        "END:VEVENT",
        "END:VCALENDAR",
    ]

    return "\r\n".join(fold_line(line) for line in lines) + "\r\n"


def ical_filename(event):
    """Return a readable file name based on the event title."""
    name = slugify(display_name(event), allow_unicode=True)
    return f"{name or slugify(gettext('Event'))}.ics"
