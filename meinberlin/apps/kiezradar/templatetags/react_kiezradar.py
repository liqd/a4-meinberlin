import json

from django import template
from django.conf import settings
from django.urls import reverse
from django.utils.html import format_html

from meinberlin.apps.kiezradar.services import email_notifications_disabled

register = template.Library()


@register.simple_tag(takes_context=True)
def react_kiezradar(context):
    attribution = ""
    mapbox_token = ""
    omt_token = ""

    if hasattr(settings, "A4_MAP_ATTRIBUTION"):
        attribution = settings.A4_MAP_ATTRIBUTION

    if hasattr(settings, "A4_MAPBOX_TOKEN"):
        mapbox_token = settings.A4_MAPBOX_TOKEN

    if hasattr(settings, "A4_OPENMAPTILES_TOKEN"):
        omt_token = settings.A4_OPENMAPTILES_TOKEN

    request = context.get("request")
    notification_email_hint = False
    if request is not None and request.user.is_authenticated:
        notification_email_hint = email_notifications_disabled(request.user)

    attributes = {
        "apiUrl": reverse("kiezradar-list"),
        "planListUrl": reverse("meinberlin_plans:plan-list"),
        "kiezradarFiltersUrl": reverse("kiezradar_filters"),
        "kiezradarNewUrl": reverse("kiezradar_new"),
        "searchProfilesUrl": reverse("search_profiles"),
        "notificationSettingsUrl": reverse("notification_settings"),
        "notificationEmailHint": notification_email_hint,
        "attribution": attribution,
        "bounds": json.dumps(settings.A4_MAP_BOUNDING_BOX),
        "baseUrl": settings.A4_MAP_BASEURL,
        "mapboxToken": mapbox_token,
        "omtToken": omt_token,
        "polygon": settings.BERLIN_POLYGON,
    }

    return format_html(
        '<div data-mb-widget="kiezradar" ' 'data-attributes="{attributes}"></div>',
        attributes=json.dumps(attributes),
    )
