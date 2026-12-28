import itertools

import factory
import pytest
from celery import Celery
from django.contrib.gis.geos import Point
from django.core.cache import cache
from django.urls import reverse
from faker import Faker
from pytest_factoryboy import register
from rest_framework.test import APIClient

from adhocracy4.test import factories as a4_factories
from adhocracy4.test.factories import categories as a4_category_factories
from adhocracy4.test.factories import labels as a4_label_factories
from adhocracy4.test.factories.maps import AreaSettingsFactory
from meinberlin.test import factories
from meinberlin.test.factories.activities import ActivityFactory
from meinberlin.test.factories.bplan import BplanFactory
from meinberlin.test.factories.extprojects import ExternalProjectFactory
from meinberlin.test.factories.likes import LikeFactory
from meinberlin.test.factories.notifications import NotificationSettingsFactory
from meinberlin.test.factories.organisations import OrganisationFactory
from meinberlin.test.factories.plans import PlanFactory

_group_name_counter = itertools.count(1)
_original_group_create = a4_factories.GroupFactory._create.__func__


def _create_unique_group(cls, model_class, *args, **kwargs):
    kwargs["name"] = f"Test Group {next(_group_name_counter)}"
    return _original_group_create(cls, model_class, *args, **kwargs)


a4_factories.GroupFactory._create = classmethod(_create_unique_group)

# The alias models limit title to 25 characters, which PostgreSQL enforces but
# SQLite does not. Faker("name") regularly exceeds that limit, so use a short
# deterministic value instead.
a4_category_factories.CategoryAliasFactory.title = factory.Sequence(
    lambda n: f"Category alias {n % 1000}"
)
a4_label_factories.LabelAliasFactory.title = factory.Sequence(
    lambda n: f"Label alias {n % 1000}"
)


def pytest_configure(config):
    Celery(task_always_eager=True)
    Faker.seed(0)


def pytest_collection_modifyitems(config, items):
    # Do not run browser e2e tests by default. Run them explicitly with
    # `py.test -m e2e` (which sets config.option.markexpr).
    if config.option.markexpr:
        return
    for item in items:
        if "e2e" in item.keywords:
            item.add_marker(pytest.mark.skip(reason="e2e: run with `py.test -m e2e`"))


register(factories.UserFactory)
register(factories.UserFactory, "user2")
register(factories.AdminFactory, "admin")
register(OrganisationFactory)
register(factories.CommentFactory)
register(factories.RatingFactory)
register(factories.ModeratorFeedbackFactory)
register(a4_category_factories.CategoryFactory)
register(a4_category_factories.CategoryAliasFactory)
register(factories.AdministrativeDistrictFactory)
register(factories.LiveStreamFactory)
register(a4_label_factories.LabelFactory)
register(a4_label_factories.LabelAliasFactory)
register(ActivityFactory)
register(PlanFactory)
register(ExternalProjectFactory)
register(BplanFactory)
register(LikeFactory)
register(NotificationSettingsFactory)

register(a4_factories.GroupFactory)
register(a4_factories.ProjectFactory)
register(a4_factories.PhaseFactory)
register(a4_factories.ModuleFactory)
register(AreaSettingsFactory)


@pytest.fixture
def apiclient():
    return APIClient()


@pytest.fixture
def smallImage():
    return factory.django.ImageField(width=200, height=200)


@pytest.fixture
def bigImage():
    return factory.django.ImageField(width=1400, height=1400)


@pytest.fixture
def ImageBMP():
    return factory.django.ImageField(width=1400, height=1400, format="BMP")


@pytest.fixture
def ImagePNG():
    return factory.django.ImageField(width=1400, height=1400, format="PNG")


@pytest.fixture
def image_factory():
    return factories.ImageFactory()


@pytest.fixture
def geos_point():
    return Point(13.397788148643649, 52.52958586909979)


def get_geojson_point():
    return {
        "type": "Feature",
        "geometry": {
            "type": "Point",
            "coordinates": [13.397788148643649, 52.52958586909979],
        },
    }


@pytest.fixture
def geojson_point():
    return {
        "type": "Feature",
        "geometry": {
            "type": "Point",
            "coordinates": [13.397788148643649, 52.52958586909979],
        },
        "properties": {"strasse": None, "haus": None, "plz": None},
    }


@pytest.fixture
def geojson_point_str():
    return '{"type": "Feature","geometry": {"type": "Point", "coordinates": [13.397788148643649, 52.52958586909979]}}'


@pytest.fixture
def login_url():
    return reverse("account_login")


@pytest.fixture
def logout_url():
    return reverse("account_logout")


@pytest.fixture
def signup_url():
    return reverse("account_signup")


@pytest.fixture(scope="function", autouse=True)
def cache_clear():
    # With pytest-xdist, each worker uses its own Redis DB (see settings/travis.py).
    yield cache
    cache.clear()
