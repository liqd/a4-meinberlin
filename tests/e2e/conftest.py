import base64
from dataclasses import dataclass
from urllib.parse import urlencode

import pytest
from django.core.exceptions import ObjectDoesNotExist
from django.db import connections
from django.db import transaction
from django.urls import reverse

# Tiny 1x1 transparent PNG used when stubbing external image/tile requests.
TRANSPARENT_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk"
    "YAAAAAYAAjCB0C8AAAAASUVORK5CYII="
)

MINIMAL_MAP_STYLE = (
    '{"version":8,"sources":{},"layers":[{"id":"background","type":"background",'
    '"paint":{"background-color":"#ffffff"}}]}'
)


@dataclass(frozen=True)
class E2EGround:
    username: str
    password: str


@pytest.fixture(scope="session")
def django_db_use_migrations():
    """Build the fresh e2e database schema from models instead of migrations.

    The spatialite database is recreated for every e2e run, and the
    a4comments migration 0016 index recreation fails on a fresh SQLite schema.
    """
    return False


@pytest.fixture(autouse=True)
def _e2e_database(transactional_db):
    """Ensure the test database is created/migrated for every e2e test.

    The live server runs in its own connection, so it needs the test database to
    be fully set up before any seeding or browsing happens.
    """
    yield


@pytest.fixture
def db_commit(django_db_blocker):
    """Run a callable against a dedicated, auto-committing DB connection.

    The live server runs on its own database connection, and pytest-django wraps
    each test in a rolled-back transaction via ``transactional_db``. Writes made
    on the default connection are invisible to the live server and are rolled
    back at the end of the test. Opening a dedicated connection with autocommit
    lets e2e tests persist seed data that the live server can see and that is not
    undone by the test's transaction.
    """

    def _commit(fn, *args, **kwargs):
        with django_db_blocker.unblock():
            connection = connections.create_connection("default")
            old_autocommit = connection.autocommit
            connection.autocommit = True
            try:
                with transaction.atomic(using="default"):
                    return fn(*args, **kwargs)
            finally:
                connection.autocommit = old_autocommit
                connection.close()

    return _commit


@pytest.fixture
def seed(django_db_blocker, db_commit):
    """Persist DB writes so the live server (separate connection) sees them.

    Created objects are written via a dedicated auto-committing connection and
    removed again on teardown so tests stay isolated from one another.
    """

    created = []

    def _seed(create, **kwargs):
        obj = db_commit(create, **kwargs)
        _collect(obj, created)
        return obj

    yield _seed

    for obj in _dependency_order(created):
        if obj.pk is None:
            continue
        db_commit(obj.delete)


def _collect(obj, created):
    """Recursively collect django model instances for later cleanup."""
    if hasattr(obj, "_meta") and hasattr(obj, "delete"):
        created.append(obj)
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            _collect(item, created)
    elif isinstance(obj, dict):
        for value in obj.values():
            _collect(value, created)


def _dependency_order(objs):
    """Order objects so children are deleted before their parents.

    Django's fast-delete collector can emit parent deletes before child deletes
    when a whole related graph cascades in one call, which violates foreign keys
    on SQLite. Deleting each object on its own connection, leaf-first, avoids the
    issue entirely.
    """
    remaining = list(objs)
    result = []

    def _parents(obj):
        parents = set()
        for field in obj._meta.fields:
            if field.is_relation and field.many_to_one and not field.auto_created:
                try:
                    parents.add(getattr(obj, field.name))
                except ObjectDoesNotExist:
                    continue
        return parents

    while remaining:
        for obj in remaining:
            children = [o for o in remaining if obj in _parents(o)]
            if not children:
                result.append(obj)
                remaining.remove(obj)
                break

    return result + remaining


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Allow Chromium to run as root in the Playwright CI container."""
    args = {**browser_type_launch_args}
    args["args"] = [*args.get("args", []), "--no-sandbox"]
    return args


@pytest.fixture
def e2e_login(page, live_server):
    """Log a Django user in through the real login page."""

    def login(user, next_url=None):
        login_url = reverse("account_login")
        if next_url:
            login_url = f"{login_url}?{urlencode({'next': next_url})}"
        page.goto(f"{live_server.url}{login_url}")
        page.locator('input[name="login"]').fill(user.email)
        page.locator('input[name="password"]').fill("password")
        page.locator('form.form--base button[type="submit"]').click()
        if next_url:
            page.wait_for_url(f"{live_server.url}{next_url}")

    return login


@pytest.fixture
def stub_external_requests(page, live_server):
    """Keep browser smoke tests deterministic and independent of the network."""

    def _handle(route):
        request = route.request
        url = request.url
        if (
            url.startswith(live_server.url)
            or url.startswith("data:")
            or url.startswith("blob:")
            or url.startswith("about:")
        ):
            route.continue_()
            return

        resource_type = request.resource_type
        if resource_type == "image":
            route.fulfill(status=200, content_type="image/png", body=TRANSPARENT_PNG)
        elif resource_type in ("xhr", "fetch") and (
            "basemap" in url or url.endswith(".json")
        ):
            route.fulfill(
                status=200, content_type="application/json", body=MINIMAL_MAP_STYLE
            )
        elif resource_type == "script":
            route.fulfill(status=200, content_type="application/javascript", body="")
        elif resource_type == "stylesheet":
            route.fulfill(status=200, content_type="text/css", body="")
        else:
            route.fulfill(status=200, body="")

    page.route("**/*", _handle)


@pytest.fixture
def browser_errors(page, live_server):
    """Collect uncaught page errors and local console errors/CSP violations."""
    errors = []

    def on_console(message):
        if message.type != "error":
            return
        location = message.location or {}
        location_url = location.get("url", "")
        if (
            location_url
            and not location_url.startswith(live_server.url)
            and not location_url.startswith("data:")
        ):
            return
        errors.append(f"console error: {message.text}")

    def on_page_error(error):
        errors.append(f"pageerror: {error}")

    page.on("console", on_console)
    page.on("pageerror", on_page_error)
    return errors
