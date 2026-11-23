import logging

from django.db.models import signals
from django.dispatch import receiver

from adhocracy4.modules.models import Module
from adhocracy4.registrations import emails as registration_emails

logger = logging.getLogger(__name__)


@receiver(signals.pre_delete, sender=Module)
def send_event_cancelled_emails(sender, instance, **kwargs):
    """Inform confirmed participants when an offline event is deleted.

    The email is sent synchronously before the cascade removes the
    registrations, so that the participants can still be resolved. A failing
    mail server must not prevent the deletion.
    """
    if not instance.event_registrations.confirmed().exists():
        return
    try:
        registration_emails.EventCancelledEmail.send(instance)
    except Exception:
        logger.exception("Could not send cancellation emails for %s", instance)
