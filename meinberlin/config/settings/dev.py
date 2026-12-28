import os
import sys

from .base import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

for template_engine in TEMPLATES:
    template_engine["OPTIONS"]["debug"] = True

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "qid$h1o8&wh#p(j)lifis*5-rf@lbiy8%^3l4x%@b$z(tli@ab"


# Cookies are not scoped by port, so parallel dev servers on the same host
# would overwrite each other's "sessionid" cookie. Include the port in the name.
# CSRF_COOKIE_NAME is left untouched: its name is hardcoded in static JS assets.
def _dev_server_port():
    argv = sys.argv
    executable = os.path.basename(argv[0])
    if executable.endswith("manage.py") and "runserver" in argv:
        for arg in argv[argv.index("runserver") + 1 :]:
            if arg.startswith("-"):
                continue
            return arg.rsplit(":", 1)[-1]
        # Django's default address:port when none is given.
        return "8000"
    if executable.startswith("granian"):
        for index, arg in enumerate(argv):
            if arg == "--port" and index + 1 < len(argv):
                return argv[index + 1]
            if arg.startswith("--port="):
                return arg.split("=", 1)[1]
    return None


_dev_port = _dev_server_port()
if _dev_port and not _dev_port.isdigit():
    _dev_port = None
if _dev_port:
    SESSION_COOKIE_NAME = f"sessionid_{_dev_port}"

WAGTAILADMIN_BASE_URL = f"http://localhost:{_dev_port or 8003}"

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "unique-snowflake",
    }
}

CELERY_TASK_ALWAYS_EAGER = True

try:
    import debug_toolbar
except ImportError:
    pass
else:
    INSTALLED_APPS += (
        "debug_toolbar",
        "meinberlin.apps.dev",
    )
    MIDDLEWARE += ("debug_toolbar.middleware.DebugToolbarMiddleware",)
    INTERNAL_IPS = ("127.0.0.1", "localhost")
    DEBUG_TOOLBAR_CONFIG = {
        "JQUERY_URL": "",
    }

CONTENT_SECURITY_POLICY_REPORT_ONLY = {
    "DIRECTIVES": {
        "default-src": [
            "'self'",
            "'unsafe-inline'",
            "'unsafe-eval'",
            "data:",
            "blob:",
            "*",
        ],
        "script-src": [
            "'self'",
            "'unsafe-inline'",
            "'unsafe-eval'",
        ],
    },
}

if os.getenv("DATABASE") == "postgresql":
    DATABASES = {
        "default": {
            "ENGINE": "django.contrib.gis.db.backends.postgis",
            "NAME": "django",
            "USER": "django",
            "PASSWORD": "",
            "HOST": "",
            "PORT": "5555",
            "OPTIONS": {},
        }
    }

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {"class": "logging.StreamHandler"},
        "null": {"class": "logging.NullHandler"},
    },
    "loggers": {"": {"handlers": ["console"], "level": "INFO"}},
}

# The local.py import happen at the end of this file so that it can overwrite
# any defaults in dev.py.
# Special cases are:
# 1) ADDITIONAL_APPS in local.py should be appended to INSTALLED_APPS.
# 2) CKEDITOR_URL should be inserted into CKEDITOR_CONFIGS in the correct location.

try:
    from .local import *
except ImportError:
    pass

add_csp_nonce_to_policies(globals())

try:
    from .polygons import *
except ImportError:
    pass

try:
    INSTALLED_APPS += tuple(ADDITIONAL_APPS)
except NameError:
    pass

try:
    CKEDITOR_CONFIGS["collapsible-image-editor"]["embed_provider"] = CKEDITOR_URL
    CKEDITOR_CONFIGS["video-editor"]["embed_provider"] = CKEDITOR_URL
except NameError:
    pass
