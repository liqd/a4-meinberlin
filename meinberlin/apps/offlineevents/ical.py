"""iCalendar export for offline events (RFC 5545)."""

import re
from datetime import timedelta
from datetime import timezone as dt_timezone
from urllib.parse import urlencode
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from bs4 import NavigableString
from django.conf import settings
from django.utils import timezone
from django.utils.text import slugify
from django.utils.translation import gettext

PRODID = "-//meinBerlin//Veranstaltungen//DE"
DEFAULT_DURATION = timedelta(hours=1)
MAX_LINE_OCTETS = 75
MAX_LINK_DESCRIPTION_LENGTH = 1000
GOOGLE_CALENDAR_URL = "https://calendar.google.com/calendar/render"
OUTLOOK_CALENDAR_URL = "https://outlook.live.com/calendar/0/deeplink/compose"
BLOCK_ELEMENTS = (
    "p",
    "div",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "blockquote",
)
TEXT_BLOCK_ELEMENTS = BLOCK_ELEMENTS + (
    "ul",
    "ol",
    "li",
    "table",
    "tr",
    "td",
    "th",
)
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


def _normalise_whitespace(soup):
    """Collapse whitespace and soft line breaks in the source text."""
    for text in soup.find_all(string=True):
        text.replace_with(re.sub(r"\s+", " ", str(text)))


def _add_list_markers(soup):
    """Turn html lists into text lists, indenting nested lists."""
    lists = soup.find_all(["ul", "ol"])
    # Process nested lists first, so that their markers are in place when the
    # surrounding list items are handled.
    lists.sort(
        key=lambda element: len(element.find_parents(["ul", "ol"])), reverse=True
    )
    for list_element in lists:
        depth = len(list_element.find_parents(["ul", "ol"]))
        indent = "  " * depth
        previous = list_element.previous_sibling
        previous_is_block = getattr(previous, "name", None) in TEXT_BLOCK_ELEMENTS
        if (
            previous is not None
            and not previous_is_block
            and not (
                isinstance(previous, NavigableString) and str(previous).endswith("\n")
            )
        ):
            list_element.insert_before("\n")
        items = list_element.find_all("li", recursive=False)
        for number, item in enumerate(items, start=1):
            marker = f"{number}." if list_element.name == "ol" else "-"
            item.insert(0, f"{indent}{marker} ")
            if not item.find(["ul", "ol"]):
                item.append("\n")


def html_to_text(html):
    """Convert the (CKEditor) html description to plain text."""
    if not html:
        return ""

    soup = BeautifulSoup(html, "html.parser")
    for element in soup.find_all(["script", "style"]):
        element.decompose()

    _normalise_whitespace(soup)
    for line_break in soup.find_all("br"):
        line_break.replace_with("\n")
    _add_list_markers(soup)
    for cell in soup.find_all(["td", "th"]):
        cell.append(" | ")
    for row in soup.find_all("tr"):
        row.append("\n")
    for element in soup.find_all(BLOCK_ELEMENTS):
        element.append("\n")

    lines = []
    for raw_line in soup.get_text().splitlines():
        stripped = raw_line.strip()
        if re.match(r"(?:-|\d+\.) ", stripped):
            # Keep the indentation of nested list items.
            indent = " " * (len(raw_line) - len(raw_line.lstrip(" ")))
            line = indent + re.sub(r"[ \t]+", " ", stripped)
        else:
            line = re.sub(r"[ \t]+", " ", stripped)
        # Collapse multiple blank lines into one.
        if line or (lines and lines[-1]):
            lines.append(line)

    return "\n".join(lines).strip()


def format_datetime(value):
    """Format a datetime as UTC value, as expected by iCalendar."""
    if timezone.is_naive(value):
        value = timezone.make_aware(value, timezone.get_default_timezone())
    return value.astimezone(dt_timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def event_description(event, event_url):
    """Return the plain text description including a link to the event."""
    description = html_to_text(event.description)
    if description:
        return f"{description}\n\n{event_url}"
    return event_url


def link_description(event, event_url):
    """Return a shortened description for calendar provider links."""
    return event_description(event, event_url)[:MAX_LINK_DESCRIPTION_LENGTH]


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
            "details": link_description(event, event_url),
        }
    )
    return f"{GOOGLE_CALENDAR_URL}?{params}"


def outlook_calendar_url(event, event_url):
    """Return an Outlook link that offers to add the event."""
    start = timezone.localtime(event.event_date)
    end = start + DEFAULT_DURATION
    params = urlencode(
        {
            "path": "/calendar/action/compose",
            "rru": "addevent",
            "subject": display_name(event),
            "startdt": start.strftime("%Y-%m-%dT%H:%M:%S"),
            "enddt": end.strftime("%Y-%m-%dT%H:%M:%S"),
            "body": link_description(event, event_url),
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
    description = event_url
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
        f"DESCRIPTION:{escape_text(description)}",
        f"URL:{event_url}",
        "END:VEVENT",
        "END:VCALENDAR",
    ]

    return "\r\n".join(fold_line(line) for line in lines) + "\r\n"


def ical_filename(event):
    """Return a readable file name based on the event title."""
    name = slugify(display_name(event), allow_unicode=True)
    return f"{name or slugify(gettext('Event'))}.ics"
