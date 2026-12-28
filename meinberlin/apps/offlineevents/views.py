import logging

from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.utils.decorators import method_decorator
from django.utils.functional import cached_property
from django.utils.http import content_disposition_header
from django.utils.translation import gettext_lazy as _
from django.views import generic
from django.views.decorators.cache import never_cache

from adhocracy4.dashboard import mixins
from adhocracy4.projects.mixins import ProjectMixin
from adhocracy4.rules import mixins as rules_mixins

from . import forms
from . import ical
from . import models

logger = logging.getLogger(__name__)


class OfflineEventModuleDetailView(
    ProjectMixin, rules_mixins.PermissionRequiredMixin, generic.TemplateView
):
    """Simple view for offline event modules when called as phase view.

    This view renders the module detail template. The module is already
    in kwargs from PhaseDispatchMixin.
    """

    get_context_from_object = False
    template_name = "meinberlin_projects/module_offline_event_detail.html"
    permission_required = "a4projects.view_project"

    def get_permission_object(self):
        return self.project

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["project"] = self.project
        context["module"] = self.module

        # Add offline event item context (same as ModuleDetailview)
        if self.module:
            item = self.module.item_set.first()
            context["offline_event_item"] = item

        return context


# Offline Events Modul Area


@method_decorator(never_cache, name="dispatch")
class OfflineEventIcalView(rules_mixins.PermissionRequiredMixin, generic.DetailView):
    """Download an offline event as an iCalendar (.ics) file."""

    model = models.OfflineEventItem

    @cached_property
    def event(self):
        return self.get_object()

    def get_queryset(self):
        return super().get_queryset().select_related("module__project")

    def get_permission_object(self):
        return self.event.module.project

    def get_permission_required(self):
        # Draft modules are not public yet, so only project editors may
        # download their event.
        if self.event.module.is_draft:
            return ["a4projects.change_project"]
        return ["a4projects.view_project"]

    def get(self, request, *args, **kwargs):
        event = self.event
        try:
            if not event.event_date:
                raise ValueError("Offline event has no date.")
            event_url = request.build_absolute_uri(event.get_absolute_url())
            content = ical.build_event_ical(event, event_url)
            filename = ical.ical_filename(event)
        except Exception:
            logger.exception(
                "Could not create calendar file for offline event %s.", event.pk
            )
            messages.error(
                request,
                _("The calendar file could not be created. Please try again."),
            )
            return HttpResponseRedirect(event.get_absolute_url())

        response = HttpResponse(content, content_type="text/calendar; charset=utf-8")
        # Apple devices open an inline calendar file directly in Calendar,
        # while the explicit .ics download should be an attachment.
        inline = request.GET.get("inline") in ("1", "true")
        response["Content-Disposition"] = content_disposition_header(
            not inline, filename
        )
        return response


class OfflineEventModuleDashboardView(
    ProjectMixin,
    mixins.DashboardBaseMixin,
    mixins.DashboardComponentMixin,
    mixins.DashboardComponentFormSignalMixin,
    SuccessMessageMixin,
    generic.UpdateView,
):
    model = models.OfflineEventItem
    template_name = "meinberlin_offlineevents/offlineevent_module_dashboard_form.html"
    permission_required = "a4projects.change_project"
    form_class = forms.OfflineEventBasicForm
    success_message = _("The module has been updated.")

    def get_permission_object(self):
        return self.project

    def form_valid(self, form):
        form.instance.creator = self.request.user
        form.instance.module = self.module
        return super().form_valid(form)

    def get_object(self, queryset=None):
        return models.OfflineEventItem.objects.filter(module=self.module).first()


class OfflineEventSettingsDashboardView(
    ProjectMixin,
    mixins.DashboardBaseMixin,
    mixins.DashboardComponentMixin,
    mixins.DashboardComponentFormSignalMixin,
    SuccessMessageMixin,
    generic.UpdateView,
):
    model = models.OfflineEventItem
    template_name = "meinberlin_offlineevents/offlineevent_settings_dashboard_form.html"
    permission_required = "a4projects.change_project"
    form_class = forms.OfflineEventItemForm
    success_message = _("The module has been updated.")

    def get_permission_object(self):
        return self.project

    def form_valid(self, form):
        form.instance.creator = self.request.user
        form.instance.module = self.module
        return super().form_valid(form)

    def get_object(self, queryset=None):
        obj = models.OfflineEventItem.objects.filter(module=self.module).first()
        if obj is None:
            obj = models.OfflineEventItem.objects.create(
                module=self.module, creator=self.request.user
            )
        return obj
