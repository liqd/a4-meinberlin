from django.contrib import auth
from django.urls import reverse

from adhocracy4.actions.models import Action
from meinberlin.apps.contrib.emails import Email
from meinberlin.apps.extprojects.models import ExternalProject
from meinberlin.apps.projects.utils import get_public_project_url
from meinberlin.apps.projects.utils import get_publish_results_reminder_initiators

User = auth.get_user_model()


def _exclude_actor(receivers, actor):
    if not actor:
        return receivers

    if hasattr(receivers, "exclude"):
        return receivers.exclude(id=actor.id)

    return [receiver for receiver in receivers if not receiver == actor]


def _exclude_moderators(receivers, action):
    if hasattr(action, "project"):
        moderator_ids = action.project.moderators.values_list("id", flat=True)

        if hasattr(receivers, "exclude"):
            return receivers.exclude(id__in=moderator_ids)

        return [user for user in receivers if user.id not in moderator_ids]

    return receivers


def _exclude_notifications_disabled(receivers, notification_type):
    if hasattr(receivers, "filter"):
        filters = {f"notification_settings__{notification_type}": True}
        return receivers.filter(**filters)

    return [
        user
        for user in receivers
        if getattr(user.notification_settings, notification_type)
    ]


class NotifyCreatorEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_creator"

    def get_receivers(self):
        action = self.object
        if hasattr(action.target, "creator"):
            receivers = [action.target.creator]
            receivers = _exclude_notifications_disabled(receivers, "notify_creator")
            receivers = _exclude_actor(receivers, action.actor)
            receivers = _exclude_moderators(receivers, action)
            return receivers
        return []


class NotifyCreatorOrContactOnModeratorFeedback(Email):
    template_name = (
        "meinberlin_notifications/emails/notify_creator_on_moderator_feedback"
    )

    def _has_contact_email(self):
        return bool(
            getattr(self.object, "contact_email", "")
            and getattr(self.object, "allow_contact", True)
        )

    def get_receivers(self):
        if self._has_contact_email():
            #  send to contact
            receivers = [self.object.contact_email]
        else:
            #  send to creator
            receivers = [self.object.creator]
            receivers = _exclude_notifications_disabled(
                receivers, "notify_creator_on_moderator_feedback"
            )
        return receivers

    def get_context(self):
        context = super().get_context()
        context["object"] = self.object
        if not self._has_contact_email():
            #  send to creator
            context["send_to_creator"] = True
        return context


class NotifyModeratorsEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_moderator"

    def get_receivers(self):
        action = self.object
        project = action.project

        # For group projects, moderation notifications only go to users who
        # are both project moderators and members of the project's group.
        # Projects without a group keep the existing moderator notifications.
        if project.group_id:
            receivers = project.moderators.filter(groups=project.group)
        else:
            receivers = project.moderators.all()

        receivers = _exclude_actor(receivers, action.actor)
        receivers = _exclude_notifications_disabled(receivers, "notify_moderator")
        return receivers


class NotifyInitiatorsOnProjectCreatedEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_initiators_project_created"

    def get_receivers(self):
        project = self.object
        creator = User.objects.get(pk=self.kwargs["creator_pk"])
        receivers = project.organisation.initiators.all()
        receivers = _exclude_actor(receivers, creator)
        receivers = _exclude_notifications_disabled(
            receivers, "notify_initiators_project_created"
        )
        return receivers

    def get_context(self):
        context = super().get_context()
        creator = User.objects.get(pk=self.kwargs["creator_pk"])
        project = self.object
        context["creator"] = creator
        context["project"] = project
        if project.project_type == "meinberlin_bplan.Bplan":
            cta_url = project.externalproject.url
            if not cta_url:
                cta_url = "{}{}".format(
                    self.get_host(),
                    reverse(
                        "a4dashboard:dashboard-bplan-project-edit",
                        kwargs={"project_slug": project.slug},
                    ),
                )
            context["cta_url"] = cta_url
        elif project.project_type == "meinberlin_extprojects.ExternalProject":
            context["cta_url"] = project.externalproject.url
        else:
            context["cta_url"] = get_public_project_url(
                project, base_url=self.get_host()
            )
        return context


class NotifyInitiatorsPublishResultsEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_initiators_publish_results"

    def get_receivers(self):
        project = self.object
        receivers = get_publish_results_reminder_initiators(project)
        receivers = _exclude_notifications_disabled(
            receivers, "notify_initiators_publish_results"
        )
        return receivers

    def get_context(self):
        context = super().get_context()
        project = self.object
        context["project"] = project
        context["result_edit_url"] = reverse(
            "a4dashboard:dashboard-result-edit",
            kwargs={"project_slug": project.slug},
        )
        return context


class NotifyFollowersOnPhaseStartedEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_followers_phase_started"

    def get_receivers(self):
        action = self.object
        receivers = User.objects.filter(
            follow__project=action.project,
            follow__enabled=True,
        )
        receivers = _exclude_notifications_disabled(
            receivers, "notify_followers_phase_started"
        )
        return receivers


class NotifyFollowersOnPhaseIsOverSoonEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_followers_phase_over_soon"

    def get_receivers(self):
        action = self.object
        receivers = User.objects.filter(
            follow__project=action.project,
            follow__enabled=True,
        )
        receivers = _exclude_notifications_disabled(
            receivers, "notify_followers_phase_over_soon"
        )
        return receivers


class NotifyFollowersOnUpcomingEventEmail(Email):
    template_name = "meinberlin_notifications/emails/notify_followers_event_upcoming"

    def get_receivers(self):
        action = self.object
        receivers = User.objects.filter(
            follow__project=action.project,
            follow__enabled=True,
        )
        receivers = _exclude_notifications_disabled(
            receivers, "notify_followers_event_upcoming"
        )
        return receivers

    def get_context(self, event_id=None, **kwargs):
        context = super().get_context(**kwargs)
        if event_id:
            from meinberlin.apps.offlineevents.models import OfflineEventItem

            try:
                context["event"] = OfflineEventItem.objects.get(id=event_id)
            except OfflineEventItem.DoesNotExist:
                pass
        return context


class NotifyUserOnSearchProfileMatch(Email):
    template_name = "meinberlin_notifications/emails/notify_new_search_profile_project"

    def get_receivers(self):
        from meinberlin.apps.kiezradar.services import email_notifications_disabled

        profile = self.object
        if email_notifications_disabled(profile.creator):
            return []
        return [profile.creator]

    def get_context(self):
        context = super().get_context()
        action = Action.objects.get(pk=self.kwargs["action_pk"])
        if action.type == "project":
            try:
                external_project = ExternalProject.objects.get(pk=action.project.pk)
                context["object"] = external_project
            except ExternalProject.DoesNotExist:
                context["object"] = action.project
            context["is_plan"] = False
        else:
            context["object"] = action.obj
            context["is_plan"] = True

        return context
