from django.db import models
from django.db import transaction
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django_ckeditor_5.fields import CKEditor5Field

from adhocracy4.images.validators import ImageAltTextValidator
from adhocracy4.modules import models as module_models

# Offline Event Modul Area


class OfflineEventItem(module_models.Item):
    name = models.CharField(
        max_length=120, verbose_name=_("Name"), null=True, blank=True
    )
    event_date = models.DateTimeField(verbose_name=_("Date"), null=True, blank=True)
    event_type = models.CharField(
        max_length=30, verbose_name=_("Event type"), null=True, blank=True
    )
    description = CKEditor5Field(
        config_name="collapsible-image-editor",
        verbose_name=_("Description"),
        validators=[ImageAltTextValidator()],
        null=True,
        blank=True,
    )

    def get_absolute_url(self):
        """Return the URL for this offline event."""
        return reverse(
            "meinberlin_offlineevents:offlineevent-detail",
            kwargs={"project_slug": self.module.project.slug, "pk": self.pk},
        )

    def save(self, *args, **kwargs):
        old_event_date = None
        event_date_changed = False
        if self.pk:
            old_event_date = (
                type(self)
                .objects.filter(pk=self.pk)
                .values_list("event_date", flat=True)
                .first()
            )
            event_date_changed = old_event_date != self.event_date

        with transaction.atomic():
            super().save(*args, **kwargs)

            if self.event_date and self.module_id:
                phase = self.module.phase_set.order_by("weight").first()
                phase.start_date = self.event_date
                phase.end_date = self.event_date
                phase.save(update_fields=["start_date", "end_date"])

                if self.name:
                    self.module.name = self.name
                    self.module.save()

            if event_date_changed and self.module_id:
                from adhocracy4.registrations import services as registration_services

                # Use a fresh module so its cached start/end date is not stale.
                module = type(self.module).objects.get(pk=self.module_id)
                registration_services.record_event_change(
                    module, "event_date", old_event_date, self.event_date
                )
