from django.urls import re_path

from adhocracy4.dashboard.urls import urlpatterns as a4dashboard_urlpatterns
from meinberlin.apps.bplan import views as bplan_views
from meinberlin.apps.extprojects import views as extproject_views
from meinberlin.apps.maps import views as map_views
from meinberlin.apps.newsletters import views as newsletter_views
from meinberlin.apps.organisations import views as organisation_views
from meinberlin.apps.plans import views as plan_views
from meinberlin.apps.plans.exports import DashboardPlanExportView

from . import views

app_name = "a4dashboard"

urlpatterns = [
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/settings/$",
        organisation_views.DashboardOrganisationUpdateView.as_view(),
        name="organisation-edit",
    ),
    re_path(
        r"^newsletters/(?P<organisation_slug>[-\w_]+)/recipients/count/$",
        newsletter_views.DashboardNewsletterRecipientCountView.as_view(),
        name="newsletter-recipient-count",
    ),
    re_path(
        r"^newsletters/(?P<organisation_slug>[-\w_]+)/create/$",
        newsletter_views.DashboardNewsletterCreateView.as_view(),
        name="newsletter-create",
    ),
    re_path(
        r"^newsletters/(?P<organisation_slug>[-\w_]+)/preview/$",
        newsletter_views.DashboardNewsletterPreviewView.as_view(),
        name="newsletter-preview",
    ),
    re_path(
        r"^newsletters/(?P<organisation_slug>[-\w_]+)/preview/send/$",
        newsletter_views.DashboardNewsletterPreviewSendView.as_view(),
        name="newsletter-preview-send",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/bplans/$",
        bplan_views.BplanProjectListView.as_view(),
        name="bplan-list",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/external-projects/$",
        extproject_views.ExternalProjectListView.as_view(),
        name="extproject-list",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/plans/$",
        plan_views.DashboardPlanListView.as_view(),
        name="plan-list",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/plans/create/$",
        plan_views.DashboardPlanCreateView.as_view(),
        name="plan-create",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/plans/export/$",
        DashboardPlanExportView.as_view(),
        name="plan-export",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)" r"/plans/(?P<pk>\d+)/$",
        plan_views.DashboardPlanUpdateView.as_view(),
        name="plan-update",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)" r"/plans/(?P<pk>\d+)/delete/$",
        plan_views.DashboardPlanDeleteView.as_view(),
        name="plan-delete",
    ),
    re_path(
        r"^publish/plan/(?P<pk>[-\w_]+)/$",
        plan_views.PlanPublishView.as_view(),
        name="plan-publish",
    ),
    re_path(
        r"^projects/(?P<project_slug>[-\w_]+)/plans-dropdown/$",
        plan_views.PlansDropdownView.as_view(),
        name="plans-dropdown",
    ),
    re_path(
        r"^projects/(?P<project_slug>[-\w_]+)/blueprints/$",
        views.ModuleBlueprintListView.as_view(),
        name="module-blueprint-list",
    ),
    re_path(
        r"^projects/(?P<project_slug>[-\w_]+)/blueprints/"
        r"(?P<blueprint_slug>[-\w_]+)/$",
        views.ModuleCreateView.as_view(),
        name="module-create",
    ),
    re_path(
        r"^publish/module/(?P<module_slug>[-\w_]+)/$",
        views.ModulePublishView.as_view(),
        name="module-publish",
    ),
    re_path(
        r"^delete/module/(?P<slug>[-\w_]+)/$",
        views.ModuleDeleteView.as_view(),
        name="module-delete",
    ),
    # Overwrite adhocracy4 core urls with meinBerlin urls
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/blueprints/"
        r"external-project/$",
        extproject_views.ExternalProjectCreateView.as_view(),
        name="external-project-create",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/blueprints/" r"bplan/$",
        bplan_views.BplanProjectCreateView.as_view(),
        name="bplan-project-create",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/projects/$",
        views.DashboardProjectListView.as_view(),
        name="project-list",
    ),
    re_path(
        r"^modules/(?P<module_slug>[-\w_]+)/area_settings/resolve-layer/$",
        map_views.MapLayerResolveView.as_view(),
        name="map-layer-resolve",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/projects/(?P<project_slug>[-\w_]+)/preview/modal/$",
        views.DashboardProjectPreviewModalView.as_view(),
        name="project-preview-modal",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/projects/(?P<project_slug>[-\w_]+)/preview/content/$",
        views.DashboardProjectPreviewContentView.as_view(),
        name="project-preview-content",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/projects/(?P<project_slug>[-\w_]+)/delete/modal/$",
        views.DashboardProjectDeleteModalView.as_view(),
        name="project-delete-modal",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/projects/(?P<project_slug>[-\w_]+)/delete/$",
        views.DashboardProjectDeleteView.as_view(),
        name="project-delete",
    ),
    re_path(
        r"^organisations/(?P<organisation_slug>[-\w_]+)/projects/create$",
        views.ProjectCreateView.as_view(),
        name="project-create",
    ),
    # Shadow the upstream unprotected redirect so direct access to a project
    # outside the user's scope is denied before any redirect happens.
    re_path(
        r"^projects/(?P<project_slug>[-\w_]+)/$",
        views.DashboardProjectUpdateView.as_view(),
        name="project-edit",
    ),
] + a4dashboard_urlpatterns
