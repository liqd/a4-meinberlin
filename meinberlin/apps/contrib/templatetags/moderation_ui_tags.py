import html

from django import template
from django.utils.html import strip_tags

register = template.Library()


@register.filter
def has_more_text(item):
    """Return whether expanding a moderation card actually reveals more text.

    adhocracy4 sets ``is_truncated`` by comparing the raw HTML with Django's
    normalising ``Truncator`` output. Entities and tag casing can differ even
    when nothing was cut, which showed a non-functional "View More" toggle.
    Compare the rendered text lengths instead.
    """
    if not isinstance(item, dict) or not item.get("is_truncated"):
        return False
    full_text = html.unescape(strip_tags(item.get("text") or ""))
    short_text = html.unescape(strip_tags(item.get("short_text") or ""))
    return len(full_text) > len(short_text)
