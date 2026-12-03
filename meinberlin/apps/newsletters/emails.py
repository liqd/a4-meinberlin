import re
from email.mime.image import MIMEImage
from email.utils import formataddr

from allauth.account.models import EmailAddress
from django.apps import apps
from django.conf import settings
from django.contrib import auth

from adhocracy4.emails.mixins import ReportToAdminEmailMixin
from meinberlin.apps.contrib.emails import Email

Organisation = apps.get_model(settings.A4_ORGANISATIONS_MODEL)
User = auth.get_user_model()


class NewsletterEmail(ReportToAdminEmailMixin, Email):
    template_name = "meinberlin_newsletters/emails/newsletter_email"

    def dispatch(self, object, *args, **kwargs):
        organisation_pk = kwargs.pop("organisation_pk", None)
        organisation = None
        if organisation_pk:
            organisation = Organisation.objects.get(pk=organisation_pk)
        kwargs["organisation"] = organisation

        return super().dispatch(object, *args, **kwargs)

    def get_reply_to(self):
        if not self.object.sender:
            return []
        sender_name = re.sub(r"[\r\n]+", " ", self.object.sender_name or "")
        local_part, _, domain = self.object.sender.rpartition("@")
        if local_part and domain:
            # `formataddr` cannot encode internationalised domains, so convert
            # only the domain part to ASCII punycode (e.g. bücher.de).
            domain = domain.encode("idna").decode("ascii")
            address = f"{local_part}@{domain}"
        else:
            address = self.object.sender
        return [formataddr((sender_name.strip(), address))]

    def render_for_receiver(self, newsletter, receiver):
        """Render the email for a single receiver without sending it."""
        self.object = newsletter
        context = self.get_context()
        context["receiver"] = receiver
        return self.render(self.template_name, context)

    def get_receivers(self):
        verified_emails = EmailAddress.objects.filter(verified=True).values("email")
        return (
            User.objects.filter(id__in=self.kwargs["participant_ids"])
            .filter(notification_settings__email_newsletter=True)
            .filter(is_active=True)
            .filter(email__in=verified_emails)
            .distinct()
        )

    def get_attachments(self):
        attachments = super().get_attachments()

        organisation = self.kwargs["organisation"]
        if organisation and organisation.logo:
            f = open(organisation.logo.path, "rb")
            logo = MIMEImage(f.read())
            logo.add_header("Content-ID", "<{}>".format("organisation_logo"))
            attachments += [logo]

        return attachments


class NewsletterPreviewEmail(NewsletterEmail):
    """Send a newsletter to a single receiver as a test."""

    subject_prefix = "[TEST]"
    # Report failures back to the initiator instead of silently aggregating them.
    enable_reporting = False

    def __init__(self, receiver):
        self.receiver = receiver

    def get_receivers(self):
        return [self.receiver]

    def render(self, template_name, context):
        subject, text, html = super().render(template_name, context)
        if not subject.strip().startswith(self.subject_prefix):
            subject = " ".join(
                part for part in (self.subject_prefix, subject.strip()) if part
            )
        return subject, text, html


class NewsletterEmailAll(NewsletterEmail):
    def get_receivers(self):
        verified_emails = EmailAddress.objects.filter(verified=True).values("email")
        return (
            User.objects.filter(notification_settings__email_newsletter=True)
            .filter(is_active=True)
            .filter(email__in=verified_emails)
            .distinct()
        )
