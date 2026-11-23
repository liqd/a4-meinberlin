import html

from django.urls import reverse
from django.utils.html import strip_tags

from adhocracy4.registrations import services


def get_event_description(module):
    """Return the plain text description of an offline event for emails."""
    item = module.item_set.first()
    if item and item.description:
        return strip_tags(html.unescape(item.description)).strip()
    return module.description or ""


def get_registration_context(module):
    """Return the template context needed to render the registration section."""
    settings = services.get_event_settings(module)
    return {
        "event_settings": settings,
        "registration_status": services.registration_status(module),
        "places_left": settings.places_left()
        if settings.registration_enabled
        else None,
        "registration_url": reverse(
            "a4registrations:register", kwargs={"module_slug": module.slug}
        ),
    }
