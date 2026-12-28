import logging
import re
import unicodedata
from pathlib import Path
from typing import Optional

from django import template
from django.conf import settings
from django.core.cache import cache
from django.core.exceptions import ImproperlyConfigured
from django.core.paginator import Paginator
from django.forms.utils import flatatt
from django.template import defaultfilters
from django.template.loader import render_to_string
from django.utils import timezone
from django.utils.encoding import force_str
from django.utils.safestring import mark_safe

from meinberlin.apps.contrib.tasks import periodic_footer_update

logger = logging.getLogger(__name__)
register = template.Library()


@register.simple_tag
def include_template_string(template, **kwargs):
    rendered_template = render_to_string(template, kwargs)
    return str(rendered_template)


@register.simple_tag
def combined_url_parameter(request_query_dict, **kwargs):
    combined_query_dict = request_query_dict.copy()
    for key in kwargs:
        combined_query_dict.setlist(key, [kwargs[key]])
    encoded_parameter = "?" + combined_query_dict.urlencode()
    return encoded_parameter


@register.simple_tag
def filter_has_perm(perm, user, objects):
    """Filter a list of objects based on user permissions."""
    if not hasattr(user, "has_perm"):
        # If the swapped user model does not support permissions, all objects
        # will be returned. This is taken from rules.templatetags.has_perm.
        return objects
    else:
        return [obj for obj in objects if user.has_perm(perm, obj)]


@register.simple_tag()
def html_date(value, displayfmt=None, datetimefmt="c", **kwargs):
    if value:
        """Format a date and wrap it in a html <time> element.

        Additional html attributes may be provided as kwargs (e.g. 'class').

        Note: Converts the value to localtime as we loose the expects_localtime
        flag functionality by directly calling the date filter from django.
        """
        localtime_value = timezone.localtime(value)
        displaydate = defaultfilters.date(localtime_value, displayfmt)
        datetime = defaultfilters.date(localtime_value, datetimefmt)
        attribs = flatatt(kwargs)
        result = '<time %s datetime="%s">%s</time>' % (attribs, datetime, displaydate)
        return mark_safe(result)


@register.filter
def classify(value):
    """
    Create a valid CSS class name from a value.

    Converts to ASCII. Converts spaces to dashes. Removes characters that
    aren't alphanumerics, underscores, or hyphens.
    Also strips leading and trailing whitespace.
    """
    if value is None:
        return "NONE"

    value = force_str(value)
    value = (
        unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    )
    value = re.sub(r"[^\w\s-]", "", value).strip()
    return mark_safe(re.sub(r"[-\s]+", "-", value))


@register.filter
def fa_class(icon):
    if hasattr(icon, "startswith") and not icon.startswith("fa"):
        return "fas fa-{icon}".format(icon=icon)
    return icon


@register.simple_tag()
def is_in_past(date):
    return date < timezone.now()


@register.simple_tag()
def tracking_enabled():
    return settings.TRACKING_ENABLED


@register.inclusion_tag("meinberlin_contrib/matomo/tracking_code.html")
def tracking_code():
    try:
        id = settings.MATOMO_SITE_ID
    except AttributeError:
        raise ImproperlyConfigured("MATOMO_SITE_ID does not exist.")
    try:
        url = settings.MATOMO_URL
    except AttributeError:
        raise ImproperlyConfigured("MATOMO_URL does not exist.")
    cookie_disabled = False
    try:
        cookie_disabled = settings.TRACKING_COOKIE_DISABLED
    except AttributeError:
        pass
    return {"id": id, "url": url, "cookie_disabled": cookie_disabled}


@register.simple_tag
def get_proper_elided_page_range(p, number, on_each_side=1, on_ends=1):
    paginator = Paginator(p.object_list, p.per_page)
    return paginator.get_elided_page_range(
        number=number, on_each_side=on_each_side, on_ends=on_ends
    )


@register.simple_tag
def get_design_page_range(paginator, number, edge=5):
    """Return a page range matching the Berlin pagination design.

    ``edge`` pages are shown at the start and end, while the middle shows one
    page before and after the current page.
    """
    last = paginator.num_pages
    if last <= edge * 2 + 1:
        return list(paginator.page_range)
    if number < edge:
        return [*range(1, edge + 1), paginator.ELLIPSIS, last]
    if number >= last - edge + 1:
        return [1, paginator.ELLIPSIS, *range(last - edge + 1, last + 1)]
    return [
        1,
        paginator.ELLIPSIS,
        number - 1,
        number,
        number + 1,
        paginator.ELLIPSIS,
        last,
    ]


@register.simple_tag
def get_external_footer() -> Optional[str]:
    """The BO footer needs to be included here as we can't include external
    html in the browser.

    If the footer is not saved in the media path it calls the celery task
    'periodic_footer_update' inline.

    Returns:
        An html block with footer content or empty if errors occured.
    """
    footer = cache.get("footer", "")
    if not footer:
        filepath = Path(settings.MEDIA_ROOT, settings.BERLIN_FOOTER_FILENAME)
        if filepath.exists():
            footer = filepath.read_text()
            cache.set("footer", footer)
        else:
            succeeded = periodic_footer_update()
            if succeeded:
                footer = cache.get("footer")
    return mark_safe(footer)
