from django.urls import path

from . import views

urlpatterns = [
    path(
        "<int:pk>/calendar.ics",
        views.OfflineEventIcalView.as_view(),
        name="offlineevent-ical",
    ),
]
