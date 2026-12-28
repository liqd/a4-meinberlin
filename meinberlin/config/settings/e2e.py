import os

from .test import *

# E2E tests run against a self-contained SQLite (spatialite) database so that
# the pytest-django live server, the Playwright browser and the seeding
# fixtures all share the same file without depending on a local/CI Postgres
# set-up. spatialite is available in the CI e2e image.
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.spatialite",
        "NAME": os.path.join(BASE_DIR, "test_db.sqlite3"),
        "TEST": {
            "NAME": os.path.join(BASE_DIR, "test_db_e2e.sqlite3"),
        },
    }
}

# E2E tests must be deterministic and self-contained: do not require the
# external captcha service on forms.
CAPTCHA_URL = ""

# Enforce a production-shaped CSP so the browser smoke tests catch policies
# that would block inline styles, scripts or allowlisted third-party scripts.
CONTENT_SECURITY_POLICY = {
    "DIRECTIVES": {
        "default-src": ["'self'", "'unsafe-inline'", "data:", "blob:"],
        "script-src-elem": [
            "'self'",
            "'unsafe-inline'",
            "http://berlin.de",
            "http://www.berlin.de",
            "https://berlin.de",
            "https://www.berlin.de",
            "https://cdn.jsdelivr.net",
        ],
        "style-src-elem": [
            "'self'",
            "'unsafe-inline'",
            "http://berlin.de",
            "http://www.berlin.de",
            "https://berlin.de",
            "https://www.berlin.de",
            "https://cdn.jsdelivr.net/npm/ol@v7.2.2/ol.css",
        ],
        "worker-src": ["'self'", "blob:"],
        "img-src": ["'self'", "data:", "blob:", "https:"],
        "font-src": ["'self'", "data:", "https://berlin.de", "https://www.berlin.de"],
        "connect-src": [
            "'self'",
            "https://berlin.de",
            "https://www.berlin.de",
            "https://basemap.berlin.de",
        ],
    }
}
CONTENT_SECURITY_POLICY_REPORT_ONLY = None

add_csp_nonce_to_policies(globals())
