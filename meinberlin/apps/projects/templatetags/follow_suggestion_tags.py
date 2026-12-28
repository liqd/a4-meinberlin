from django import template
from django.urls import reverse

from .. import follow_suggestions

register = template.Library()


@register.inclusion_tag(
    "meinberlin_projects/includes/follow_suggestion.html", takes_context=True
)
def follow_suggestion(context, project):
    request = context.get("request")
    if not request or not project:
        return {"render": False}

    confirmed_project = getattr(request, "follow_suggestion_confirmed_project", None)
    auto_follow = confirmed_project == project.pk

    initial_type = None
    if auto_follow:
        initial_trigger = False
        # Consume the marker now that the matching project banner renders.
        request.session.pop(
            follow_suggestions.FOLLOW_SUGGESTION_CONFIRMATION_SESSION_KEY, None
        )
        request.follow_suggestion_confirmed_project = None
    else:
        initial_type = follow_suggestions.pop_trigger(request, project)
        initial_trigger = initial_type is not None

        if follow_suggestions.is_following(request.user, project):
            return {"render": False}

        if not follow_suggestions.may_show(request):
            return {"render": False}

    guest = follow_suggestions.is_guest(request.user)
    auth_urls = follow_suggestions.follow_after_auth_urls(request, project)

    return {
        "render": True,
        # Inclusion tags don't receive context processors, so pass the request
        # explicitly for `request.user.is_authenticated` in the template.
        "request": request,
        "project": project,
        "guest": guest,
        "auto_follow": auto_follow,
        "initial_trigger": initial_trigger,
        "initial_type": initial_type or "",
        "claim_url": reverse("follow_suggestion_claim", kwargs={"slug": project.slug}),
        "follow_url": reverse("follows-detail", kwargs={"project__slug": project.slug}),
        "notification_settings_url": reverse("notification_settings"),
        "followed_projects_url": reverse("followed_projects"),
        **auth_urls,
    }
