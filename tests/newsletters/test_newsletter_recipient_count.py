import pytest
from django.core import mail
from django.urls import reverse
from django.utils import translation

from adhocracy4.follows import models as follow_models
from meinberlin.apps.newsletters import models as newsletter_models


def count_url(organisation):
    return reverse(
        "a4dashboard:newsletter-recipient-count",
        kwargs={"organisation_slug": organisation.slug},
    )


def create_url(organisation):
    return reverse(
        "a4dashboard:newsletter-create",
        kwargs={"organisation_slug": organisation.slug},
    )


def newsletter_data(project, **overrides):
    data = {
        "sender_name": "Jane Doe",
        "sender": "jane@example.org",
        "subject": "Newsletter subject",
        "body": "<p>Hello world</p>",
        "receivers": newsletter_models.PROJECT,
        "organisation": project.organisation.pk,
        "project": project.pk,
        "send": "Send",
    }
    data.update(overrides)
    return data


def request_count(client, target_project, **overrides):
    with translation.override("en"):
        return client.post(
            count_url(target_project.organisation),
            {
                "receivers": newsletter_models.PROJECT,
                "project": target_project.pk,
                **overrides,
            },
        )


@pytest.mark.django_db
def test_newsletter_form_contains_live_recipient_count(client, admin, project):
    client.login(username=admin.email, password="password")

    response = client.get(create_url(project.organisation))
    content = response.content.decode()

    assert response.status_code == 200
    assert 'id="newsletter-recipient-count"' in content
    assert 'role="status"' in content
    assert 'aria-live="polite"' in content
    assert 'aria-atomic="true"' in content
    assert 'aria-describedby="newsletter-recipient-count"' in content
    assert "newsletter_recipient_count" in content


@pytest.mark.django_db
def test_recipient_count_requires_permission(client, project, user):
    client.login(username=user.email, password="password")

    response = request_count(client, project)

    assert response.status_code == 403


@pytest.mark.django_db
def test_recipient_count_limits_projects_to_group_members(
    client, organisation, project_factory, user_factory, group_factory
):
    group = group_factory()
    other_group = group_factory()
    organisation.groups.add(group, other_group)
    group_member = user_factory.create(groups=(group,))

    own_project = project_factory(organisation=organisation)
    own_project.group = group
    own_project.save()
    other_project = project_factory(organisation=organisation)
    other_project.group = other_group
    other_project.save()

    client.login(username=group_member.email, password="password")

    assert request_count(client, own_project).json()["visible"] is True
    assert request_count(client, other_project).json() == {"visible": False}


@pytest.mark.django_db
def test_recipient_count_counts_only_actual_receivers(
    client, admin, project, user_factory, follow_factory, email_address_factory
):
    follower1 = user_factory(get_newsletters=True)
    follower2 = user_factory(get_newsletters=True)
    opted_out = user_factory()
    unverified = user_factory(get_newsletters=True)
    inactive = user_factory(get_newsletters=True, is_active=False)
    disabled_follow = user_factory(get_newsletters=True)

    for user in (
        follower1,
        follower2,
        opted_out,
        unverified,
        inactive,
        disabled_follow,
    ):
        email_address_factory(
            user=user,
            email=user.email,
            primary=True,
            verified=user is not unverified,
        )

    follow_models.Follow.objects.all().delete()
    follow_factory(creator=follower1, project=project)
    follow_factory(creator=follower2, project=project)
    follow_factory(creator=opted_out, project=project)
    follow_factory(creator=unverified, project=project)
    follow_factory(creator=inactive, project=project)
    follow_factory(creator=disabled_follow, project=project, enabled=False)

    client.login(username=admin.email, password="password")
    response = request_count(client, project)

    assert response.status_code == 200
    data = response.json()
    assert data["visible"] is True
    assert data["count"] == 2
    assert "2 followers" in data["text"]
    assert "opted to receive newsletters" in data["text"]
    assert "these people" in data["text"]


@pytest.mark.django_db
def test_recipient_count_uses_singular_for_one_receiver(
    client, admin, project, user_factory, follow_factory, email_address_factory
):
    follower = user_factory(get_newsletters=True)
    email_address_factory(
        user=follower, email=follower.email, primary=True, verified=True
    )
    follow_models.Follow.objects.all().delete()
    follow_factory(creator=follower, project=project)

    client.login(username=admin.email, password="password")
    data = request_count(client, project).json()

    assert data["count"] == 1
    assert "1 follower" in data["text"]
    assert "1 followers" not in data["text"]
    assert "opted to receive newsletters" in data["text"]
    assert "this person" in data["text"]


@pytest.mark.django_db
def test_recipient_count_is_hidden_without_project(
    client, admin, project, project_factory
):
    other_project = project_factory()
    client.login(username=admin.email, password="password")

    assert request_count(client, project, project="").json() == {"visible": False}
    assert request_count(
        client, project, receivers=newsletter_models.ORGANISATION
    ).json() == {"visible": False}
    assert request_count(client, project, project=other_project.pk).json() == {
        "visible": False
    }


@pytest.mark.django_db
def test_recipient_count_reflects_current_follow_state(
    client, admin, project, user_factory, follow_factory, email_address_factory
):
    follower = user_factory(get_newsletters=True)
    email_address_factory(
        user=follower, email=follower.email, primary=True, verified=True
    )
    follow_models.Follow.objects.all().delete()
    follow = follow_factory(creator=follower, project=project)

    client.login(username=admin.email, password="password")
    assert request_count(client, project).json()["count"] == 1

    follow.enabled = False
    follow.save()

    assert request_count(client, project).json()["count"] == 0


@pytest.mark.django_db
def test_recipient_count_matches_sent_newsletter(
    client, admin, project, user_factory, follow_factory, email_address_factory
):
    follower1 = user_factory(get_newsletters=True)
    follower2 = user_factory(get_newsletters=True)
    opted_out = user_factory()
    disabled_follow = user_factory(get_newsletters=True)

    for user in (follower1, follower2, opted_out, disabled_follow):
        email_address_factory(user=user, email=user.email, primary=True, verified=True)

    follow_models.Follow.objects.all().delete()
    follow_factory(creator=follower1, project=project)
    follow_factory(creator=follower2, project=project)
    follow_factory(creator=opted_out, project=project)
    follow_factory(creator=disabled_follow, project=project, enabled=False)

    client.login(username=admin.email, password="password")
    count = request_count(client, project).json()["count"]

    mail.outbox = []
    response = client.post(create_url(project.organisation), newsletter_data(project))

    assert response.status_code == 302
    assert len(mail.outbox) == count == 2
    assert sorted(email.to[0] for email in mail.outbox) == sorted(
        [follower1.email, follower2.email]
    )


@pytest.mark.django_db
def test_restricted_newsletter_form_contains_live_recipient_count(
    client, project, user
):
    project.organisation.groups.add(project.group)
    user.groups.add(project.group)
    client.login(username=user.email, password="password")

    response = client.get(create_url(project.organisation))
    content = response.content.decode()

    assert response.status_code == 200
    assert "meinberlin_newsletters/restricted_newsletter_dashboard_form.html" in [
        template.name for template in response.templates
    ]
    assert 'id="newsletter-recipient-count"' in content
    assert "data-recipient-count-url=" in content
    assert 'aria-describedby="newsletter-recipient-count"' in content
    assert "newsletter_recipient_count" in content
