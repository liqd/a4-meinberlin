from django import template

from adhocracy4.modules.models import Module
from adhocracy4.phases.models import Phase
from meinberlin.apps.activities.models import Activity
from meinberlin.apps.offlineevents import ical

register = template.Library()


@register.simple_tag(takes_context=True)
def event_calendar_urls(context, event):
    """Return links to add the event to Google Calendar or Outlook."""
    event_url = event.get_absolute_url()
    request = context.get("request")
    if request is not None:
        event_url = request.build_absolute_uri(event_url)
    return {
        "google": ical.google_calendar_url(event, event_url),
        "outlook": ical.outlook_calendar_url(event, event_url),
    }


@register.filter
def is_phase(obj):
    return isinstance(obj, Phase)


@register.filter
def is_module(obj):
    return isinstance(obj, Module)


@register.filter
def has_activity(obj):
    try:
        return isinstance(obj.item_set.first().activity, Activity)
    except AttributeError:
        try:
            return isinstance(
                obj.future_phases.first().module.item_set.first().activity, Activity
            )
        except AttributeError:
            return isinstance(obj, Activity)
