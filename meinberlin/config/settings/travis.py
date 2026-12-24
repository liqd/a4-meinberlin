import os
import re
from urllib.parse import urlsplit

from .test import *


def _redis_base():
    """Allow local runs to point at their own Redis instance."""
    url = urlsplit(os.environ.get("CACHE_URL", "redis://127.0.0.1:6379"))
    return f"{url.scheme}://{url.netloc}"


def _xdist_redis_location():
    """Separate Redis DB per pytest-xdist worker (cache.clear() flushes the whole DB)."""
    base = _redis_base()
    worker = os.environ.get("PYTEST_XDIST_WORKER")
    if not worker:
        return f"{base}/1"
    match = re.fullmatch(r"gw(\d+)", worker)
    if match:
        return f"{base}/{int(match.group(1)) + 2}"
    return f"{base}/1"


CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": _xdist_redis_location(),
    }
}

DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "USER": os.environ.get("PGUSER", "postgres"),
        "PASSWORD": os.environ.get("PGPASSWORD", ""),
        "NAME": os.environ.get("PGDATABASE", "django"),
        "HOST": os.environ.get("PGHOST", ""),
        "PORT": os.environ.get("PGPORT", ""),
        "TEST": {"NAME": os.environ.get("PGTESTDATABASE", "django_test")},
    }
}
