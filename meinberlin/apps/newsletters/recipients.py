from allauth.account.models import EmailAddress
from django.contrib import auth

from adhocracy4.follows.models import Follow

from . import models

User = auth.get_user_model()


def get_newsletter_receivers(receivers, organisation, project=None):
    """Return the users a newsletter with the given settings is sent to.

    Used for the live recipient count and the preview. Keep in sync with
    ``NewsletterEmail.get_receivers`` and the participant selection in
    ``DashboardNewsletterCreateView.form_valid`` so the displayed count matches
    the actual recipients.
    """
    verified_emails = EmailAddress.objects.filter(verified=True).values("email")
    users = User.objects.filter(
        notification_settings__email_newsletter=True,
        is_active=True,
        email__in=verified_emails,
    )

    if receivers == models.PROJECT:
        if project is None:
            return users.none()
        participant_ids = Follow.objects.filter(
            project=project, enabled=True
        ).values_list("creator", flat=True)
        users = users.filter(id__in=participant_ids)
    elif receivers == models.ORGANISATION:
        participant_ids = Follow.objects.filter(
            project__organisation=organisation, enabled=True
        ).values_list("creator", flat=True)
        users = users.filter(id__in=participant_ids)
    elif receivers == models.INITIATOR:
        users = users.filter(
            id__in=organisation.initiators.values_list("pk", flat=True)
        )

    # PLATFORM receivers are all newsletter subscribers.
    return users.distinct()
