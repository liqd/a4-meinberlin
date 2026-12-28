from datetime import timedelta

from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from rest_framework import status
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from adhocracy4.api.permissions import ViewSetRulesPermission
from adhocracy4.projects.guest_users import is_guest_user

from .models import KiezRadar
from .models import SearchProfile
from .serializers import KiezRadarSerializer
from .serializers import SearchProfileSerializer
from .services import delete_kiez_notifications

SAVE_SEARCH_BANNER_INTERVAL = timedelta(days=30)


class KiezRadarViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing KiezRadar objects.
    """

    queryset = KiezRadar.objects.all()
    serializer_class = KiezRadarSerializer
    permission_classes = [ViewSetRulesPermission]

    def create(self, request, *args, **kwargs):
        user = request.user

        with transaction.atomic():
            User = get_user_model()

            locked_user = User.objects.select_for_update().get(id=user.id)

            current_count = KiezRadar.objects.filter(creator=locked_user).count()

            if current_count >= KiezRadar.KIEZRADAR_LIMIT:
                raise ValidationError(
                    detail={
                        "error": f"Users can only have up to {KiezRadar.KIEZRADAR_LIMIT} kiezradar filters."
                    }
                )

            # Create serializer WITHOUT the validation check (or with safe version)
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            instance = serializer.save(creator=locked_user)

            response_serializer = self.get_serializer(instance)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    def get_permission_object(self):
        return None

    @transaction.atomic
    def perform_update(self, serializer):
        from django.contrib.auth import get_user_model

        User = get_user_model()
        User.objects.select_for_update().get(id=self.request.user.id)
        serializer.save()

    @transaction.atomic
    def perform_destroy(self, instance):
        delete_kiez_notifications(instance)
        instance.delete()

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return KiezRadar.objects.filter(creator=self.request.user)
        return KiezRadar.objects.none()


class SearchProfileViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing SearchProfile objects.
    """

    queryset = SearchProfile.objects.select_related("query").all()
    serializer_class = SearchProfileSerializer
    permission_classes = [ViewSetRulesPermission]

    def perform_create(self, serializer):
        """
        Override to save the user from the request.
        """
        serializer.save(creator=self.request.user)

    def get_permission_object(self):
        return None

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return SearchProfile.objects.filter(creator=self.request.user)
        return SearchProfile.objects.none()


class SaveSearchBannerMarkView(APIView):
    """Record that the save-search banner was shown to the current user.

    The timestamp is only set if the banner is due (never shown or shown
    more than 30 days ago) and the user has no saved search profiles.
    Repeated calls within the 30-day window do not extend it.

    Returns whether this request claimed the display window, so that only
    the caller that set the timestamp shows the banner.
    """

    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        user = request.user

        if is_guest_user(user):
            return Response({"claimed": False}, status=status.HTTP_200_OK)

        if SearchProfile.objects.filter(creator=user).exists():
            return Response({"claimed": False}, status=status.HTTP_200_OK)

        now = timezone.now()
        threshold = now - SAVE_SEARCH_BANNER_INTERVAL
        User = get_user_model()
        updated = (
            User.objects.filter(id=user.id)
            .filter(
                Q(last_save_search_banner_shown_at__isnull=True)
                | Q(last_save_search_banner_shown_at__lt=threshold)
            )
            .update(last_save_search_banner_shown_at=now)
        )

        return Response({"claimed": bool(updated)}, status=status.HTTP_200_OK)
