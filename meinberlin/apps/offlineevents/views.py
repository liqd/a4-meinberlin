from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.views import generic

from adhocracy4.dashboard import mixins
from adhocracy4.projects.mixins import ProjectMixin
from adhocracy4.registrations import models as registration_models
from adhocracy4.registrations import services as registration_services
from adhocracy4.rules import mixins as rules_mixins

from . import forms
from . import models
from . import utils as offlineevent_utils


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
            context.update(offlineevent_utils.get_registration_context(self.module))

        return context


# Offline Events Modul Area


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


class OfflineEventRegistrationDashboardView(
    ProjectMixin,
    mixins.DashboardBaseMixin,
    mixins.DashboardComponentMixin,
    mixins.DashboardComponentFormSignalMixin,
    SuccessMessageMixin,
    generic.UpdateView,
):
    model = registration_models.EventSettings
    template_name = (
        "meinberlin_offlineevents/offlineevent_registration_dashboard_form.html"
    )
    permission_required = "a4projects.change_project"
    form_class = forms.OfflineEventRegistrationSettingsForm
    success_message = _("The registration settings have been updated.")

    def get_permission_object(self):
        return self.project

    def get_object(self, queryset=None):
        return registration_services.get_event_settings(self.module, create=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        confirmed = self.module.event_registrations.confirmed()
        confirmed_count = confirmed.count()
        search_query = self.request.GET.get("q", "").strip()
        registrations = confirmed.order_by("confirmed_at")
        if search_query:
            registrations = registrations.filter(
                Q(name__icontains=search_query) | Q(email__icontains=search_query)
            )

        has_limit = self.object.max_participants is not None
        places_left = self.object.places_left()
        progress_percent = 0
        if has_limit and self.object.max_participants:
            progress_percent = min(
                round(confirmed_count * 100 / self.object.max_participants), 100
            )

        context.update(
            {
                "registrations": registrations,
                "confirmed_count": confirmed_count,
                "search_query": search_query,
                "places_left": places_left,
                "max_participants": self.object.max_participants,
                "has_limit": has_limit,
                "progress_percent": progress_percent,
                "show_places": self.object.registration_enabled or confirmed_count > 0,
                "places_disabled": not self.object.registration_enabled,
                "show_progress": self.object.registration_enabled and has_limit,
                "export_url": reverse(
                    "a4dashboard:offlineevent-registration-export",
                    kwargs={"module_slug": self.module.slug},
                ),
            }
        )
        return context
