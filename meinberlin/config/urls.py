"""meinberlin URL Configuration."""

from urllib.parse import urlsplit

from allauth.account import views as allauth_views
from django.conf import settings
from django.contrib import admin
from django.urls import include
from django.urls import path
from django.urls import re_path
from django.views.generic import TemplateView
from django.views.i18n import JavaScriptCatalog
from django_ckeditor_5 import views as ckeditor5_views
from drf_spectacular.views import SpectacularAPIView
from drf_spectacular.views import SpectacularRedocView
from drf_spectacular.views import SpectacularSwaggerView
from guest_user.decorators import regular_user_required
from rest_framework import routers
from wagtail.contrib.sitemaps import views as wagtail_sitemap_views
from wagtail.contrib.sitemaps.sitemap_generator import Sitemap as WagtailSitemap

from adhocracy4.api import routers as a4routers
from adhocracy4.comments_async.api import CommentViewSet
from adhocracy4.moderation import urls as moderation_urls
from adhocracy4.polls.api import PollViewSet
from adhocracy4.ratings.api import RatingViewSet
from adhocracy4.reports.api import ReportViewSet
from meinberlin.apps.account.api import FollowedProjectsListViewSet
from meinberlin.apps.bplan.api import BplanViewSet
from meinberlin.apps.budgeting.api import ProposalViewSet
from meinberlin.apps.contrib import views as contrib_views
from meinberlin.apps.contrib.sitemaps.adhocracy4_sitemap import Adhocracy4Sitemap
from meinberlin.apps.contrib.sitemaps.static_sitemap import StaticSitemap
from meinberlin.apps.documents.api import DocumentViewSet
from meinberlin.apps.extprojects.api import ExternalProjectListViewSet
from meinberlin.apps.ideas.api import IdeaViewSet
from meinberlin.apps.kiezkasse.api import KiezkasseViewSet
from meinberlin.apps.kiezradar.api import KiezRadarViewSet
from meinberlin.apps.kiezradar.api import SaveSearchBannerMarkView
from meinberlin.apps.kiezradar.api import SearchProfileViewSet
from meinberlin.apps.likes.api import LikesViewSet
from meinberlin.apps.likes.routers import LikesDefaultRouter
from meinberlin.apps.livequestions.api import LiveQuestionViewSet
from meinberlin.apps.mapideas.api import MapIdeaViewSet
from meinberlin.apps.maptopicprio.api import MapTopicViewSet
from meinberlin.apps.moderatorremark.api import ModeratorRemarkViewSet
from meinberlin.apps.modules.api import ItemViewSet
from meinberlin.apps.notifications.api import NotificationSettingsViewSet
from meinberlin.apps.notifications.api import NotificationViewSet
from meinberlin.apps.plans.api import PlansListViewSet
from meinberlin.apps.projects.api import FollowViewSet
from meinberlin.apps.projects.api import PrivateProjectListViewSet
from meinberlin.apps.projects.api import ProjectListViewSet
from meinberlin.apps.projects.views import FollowSuggestionClaimView
from meinberlin.apps.topicprio.api import TopicViewSet
from meinberlin.apps.users.decorators import user_is_project_admin
from meinberlin.apps.users.views import CustomEmailVerificationSentView
from meinberlin.apps.users.views import CustomLoginView
from meinberlin.apps.users.views import CustomSignupView
from meinberlin.apps.users.views import GuestCreateView
from meinberlin.apps.users.views import LogoutView
from meinberlin.apps.votes.api import TokenVoteViewSet
from meinberlin.apps.votes.routers import TokenVoteDefaultRouter

js_info_dict = {
    "packages": ("adhocracy4.comments",),
}

router = routers.DefaultRouter()
router.register(r"notifications", NotificationViewSet, basename="notifications")
router.register(r"follows", FollowViewSet, basename="follows")
router.register(r"kiezradar", KiezRadarViewSet, basename="kiezradar")
router.register(
    r"followed-projects", FollowedProjectsListViewSet, basename="followed-projects"
),
router.register(r"searchprofiles", SearchProfileViewSet, basename="searchprofiles")
router.register(r"reports", ReportViewSet, basename="reports")
router.register(r"polls", PollViewSet, basename="polls")
router.register(r"items", ItemViewSet, basename="items")
router.register(
    r"notification-settings",
    NotificationSettingsViewSet,
    basename="notification-settings",
)
router.register(r"projects", ProjectListViewSet, basename="projects")
router.register(
    r"privateprojects", PrivateProjectListViewSet, basename="privateprojects"
)
router.register(r"plans", PlansListViewSet, basename="plans")
router.register(r"extprojects", ExternalProjectListViewSet, basename="extprojects")

module_router = a4routers.ModuleDefaultRouter()
# FIXME: rename to 'chapters'
module_router.register(r"documents", DocumentViewSet, basename="chapters")
module_router.register(r"questions", LiveQuestionViewSet, basename="questions")
module_router.register(r"proposals", ProposalViewSet, basename="proposals")
module_router.register(r"ideas", IdeaViewSet, basename="ideas")
module_router.register(r"mapideas", MapIdeaViewSet, basename="mapideas")
module_router.register(r"topics", TopicViewSet, basename="topics")
module_router.register(r"map-topics", MapTopicViewSet, basename="map-topics")
module_router.register(
    r"kiezkasse-proposals", KiezkasseViewSet, basename="kiezkasse-proposals"
)

likes_router = LikesDefaultRouter()
likes_router.register(r"likes", LikesViewSet, basename="likes")

orga_router = a4routers.OrganisationDefaultRouter()
orga_router.register(r"bplan", BplanViewSet, basename="bplan")

ct_router = a4routers.ContentTypeDefaultRouter()
ct_router.register(r"comments", CommentViewSet, basename="comments")
ct_router.register(r"ratings", RatingViewSet, basename="ratings")
ct_router.register(
    r"moderatorremarks", ModeratorRemarkViewSet, basename="moderatorremarks"
)

tokenvote_router = TokenVoteDefaultRouter()
tokenvote_router.register(r"tokenvotes", TokenVoteViewSet, basename="tokenvotes")

sitemaps = {
    "adhocracy4": Adhocracy4Sitemap,
    "wagtail": WagtailSitemap,
    "static": StaticSitemap,
}

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("dashboard/", include("meinberlin.apps.dashboard.urls")),
    path("moderation/", include(moderation_urls)),
    path("account/", include("meinberlin.apps.account.urls")),
    path("account/", include("meinberlin.apps.kiezradar.urls")),
    path("embed/", include("meinberlin.apps.embed.urls")),
    path(
        "initiators/",
        include(
            ("meinberlin.apps.initiators.urls", "meinberlin_initiators"),
            "meinberlin_initiators",
        ),
    ),
    path("admin/", include("wagtail.admin.urls")),
    path("accounts/login/", CustomLoginView.as_view(), name="account_login"),
    path("accounts/signup/", CustomSignupView.as_view(), name="account_signup"),
    path(
        "accounts/confirm-email/",
        CustomEmailVerificationSentView.as_view(),
        name="account_email_verification_sent",
    ),
    path(
        "accounts/guests/login/",
        GuestCreateView.as_view(),
        name="guest_create",
    ),
    path("accounts/logout/", LogoutView.as_view(), name="account_logout"),
    # Block guests from allauth account-management pages (they must convert
    # first). These override allauth's defaults and must precede the include.
    path(
        "accounts/email/",
        regular_user_required(allauth_views.EmailView.as_view()),
        name="account_email",
    ),
    path(
        "accounts/password/change/",
        regular_user_required(allauth_views.PasswordChangeView.as_view()),
        name="account_change_password",
    ),
    path(
        "accounts/password/set/",
        regular_user_required(allauth_views.PasswordSetView.as_view()),
        name="account_set_password",
    ),
    path("accounts/", include("allauth.urls")),
    path("documents/", include("wagtail.documents.urls")),
    path("projekte/", include("meinberlin.apps.projects.urls")),
    path(
        "veranstaltungen/",
        include(
            ("meinberlin.apps.offlineevents.urls", "meinberlin_offlineevents"),
            "meinberlin_offlineevents",
        ),
    ),
    path(
        "api/geodata/",
        include(
            ("meinberlin.apps.geodata.urls", "meinberlin_geodata"), "meinberlin_geodata"
        ),
    ),
    path(
        "ideas/",
        include(("meinberlin.apps.ideas.urls", "meinberlin_ideas"), "meinberlin_ideas"),
    ),
    path(
        "kiezkasse/",
        include(
            ("meinberlin.apps.kiezkasse.urls", "meinberlin_kiezkasse"),
            "meinberlin_kiezkasse",
        ),
    ),
    path(
        "mapideas/",
        include(
            ("meinberlin.apps.mapideas.urls", "meinberlin_mapideas"),
            "meinberlin_mapideas",
        ),
    ),
    path(
        "text/",
        include(
            ("meinberlin.apps.documents.urls", "meinberlin_documents"),
            "meinberlin_documents",
        ),
    ),
    path(
        "budgeting/",
        include(
            ("meinberlin.apps.budgeting.urls", "meinberlin_budgeting"),
            "meinberlin_budgeting",
        ),
    ),
    path(
        "topicprio/",
        include(
            ("meinberlin.apps.topicprio.urls", "meinberlin_topicprio"),
            "meinberlin_topicprio",
        ),
    ),
    path(
        "maptopicprio/",
        include(
            ("meinberlin.apps.maptopicprio.urls", "meinberlin_maptopicprio"),
            "meinberlin_maptopicprio",
        ),
    ),
    path(
        "platform-emails/",
        include(
            ("meinberlin.apps.platformemails.urls", "meinberlin_platformemails"),
            "meinberlin_platformemails",
        ),
    ),
    path(
        "questions/",
        include(
            ("meinberlin.apps.livequestions.urls", "meinberlin_livequestions"),
            "meinberlin_livequestions",
        ),
    ),
    path(
        "",
        include(("meinberlin.apps.plans.urls", "meinberlin_plans"), "meinberlin_plans"),
    ),
    path(
        "api/save-search-banner/mark-shown/",
        SaveSearchBannerMarkView.as_view(),
        name="save-search-banner-mark-shown",
    ),
    path("api/", include(ct_router.urls)),
    path("api/", include(likes_router.urls)),
    path("api/", include(module_router.urls)),
    path("api/", include(orga_router.urls)),
    path("api/", include(tokenvote_router.urls)),
    path("api/", include(router.urls)),
    path(
        "api/follow-suggestion/<slug:slug>/",
        FollowSuggestionClaimView.as_view(),
        name="follow_suggestion_claim",
    ),
    # API Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    path(
        "ckeditor5/image_upload/",
        user_is_project_admin(ckeditor5_views.upload_file),
        name="ck_editor_5_upload_file",
    ),
    path(
        "sitemap.xml",
        wagtail_sitemap_views.index,
        {"sitemaps": sitemaps, "sitemap_url_name": "sitemaps"},
    ),
    re_path(
        r"^sitemap-(?P<section>.+)\.xml$",
        wagtail_sitemap_views.sitemap,
        {"sitemaps": sitemaps},
        name="sitemaps",
    ),
    path(
        "robots.txt",
        TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
        name="robots_file",
    ),
    path("components/", contrib_views.ComponentLibraryView.as_view()),
    path("bo_components/", contrib_views.BoComponentLibraryView.as_view()),
    path("jsi18n/", JavaScriptCatalog.as_view(), name="javascript-catalog"),
    path("", include("wagtail.urls")),
]

if settings.DEBUG:
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    # Serve static locally
    urlpatterns += staticfiles_urlpatterns()
    try:
        import debug_toolbar
    except ImportError:
        pass
    else:
        urlpatterns = [
            path("__debug__/", include(debug_toolbar.urls)),
        ] + urlpatterns

if (settings.DEBUG or getattr(settings, "SERVE_MEDIA", False)) and not urlsplit(
    settings.MEDIA_URL
).netloc:
    # Serve media from Django: locally in debug mode, and in container
    # deployments without a separate reverse proxy for MEDIA_ROOT
    # (SERVE_MEDIA=true, MEDIA_URL without host). Production keeps
    # SERVE_MEDIA=false or points MEDIA_URL at nginx.
    from django.views.static import serve

    urlpatterns += [
        path(
            settings.MEDIA_URL.strip("/") + "/<path:path>",
            serve,
            {"document_root": settings.MEDIA_ROOT},
        ),
    ]
