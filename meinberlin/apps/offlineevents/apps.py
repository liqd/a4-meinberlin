from django.apps import AppConfig


class Config(AppConfig):
    name = "meinberlin.apps.offlineevents"
    label = "meinberlin_offlineevents"

    def ready(self):
        from . import signals  # noqa: F401
