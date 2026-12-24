import pytest
from django.contrib.contenttypes.models import ContentType
from django.core.paginator import Paginator
from django.urls import reverse
from django.utils import translation

from adhocracy4.reports.models import Report
from meinberlin.apps.contrib.templatetags.contrib_tags import get_design_page_range
from meinberlin.test.factories.ideas import IdeaFactory


@pytest.fixture
def moderated_project(project_factory, user):
    return project_factory(moderators=[user])


@pytest.mark.django_db
def test_dashboard_lists_moderated_projects(client, user, moderated_project):
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    assert response.status_code == 200
    assert moderated_project in response.context["moderated_projects"]


@pytest.mark.django_db
def test_dashboard_is_empty_for_non_moderator(client, user2):
    client.login(username=user2.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    assert response.status_code == 200
    assert list(response.context["moderated_projects"]) == []


@pytest.mark.django_db
def test_dashboard_uses_batched_stats(
    client, user, moderated_project, module_factory, comment_factory
):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    comment_factory(content_object=idea)
    Report.objects.create(
        creator=user,
        content_type=ContentType.objects.get_for_model(idea),
        object_pk=idea.pk,
        description="report",
    )
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    assert response.status_code == 200
    project = list(response.context["moderated_projects"])[0]
    assert project.total_count == 2
    assert project.open_count == 2
    assert project.resolved_count == 0
    assert project.report_count == 1
    assert project.last_report_at is not None


@pytest.mark.django_db
def test_dashboard_query_count_does_not_scale_with_projects(
    client,
    user,
    project_factory,
    module_factory,
    comment_factory,
    django_assert_max_num_queries,
):
    for _ in range(20):
        project = project_factory(moderators=[user])
        module = module_factory(project=project)
        idea = IdeaFactory(module=module)
        comment_factory(content_object=idea)
    client.login(username=user.email, password="password")

    with django_assert_max_num_queries(50):
        response = client.get(reverse("a4moderation:dashboard"))

    assert response.status_code == 200
    assert len(response.context["moderated_projects"]) == 10
    assert response.context["is_paginated"] is True
    assert response.context["page_obj"].paginator.count == 20


@pytest.mark.django_db
def test_dashboard_paginates_projects(client, user, project_factory, module_factory):
    for _ in range(11):
        project = project_factory(moderators=[user])
        module = module_factory(project=project)
        IdeaFactory(module=module)
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    assert response.status_code == 200
    assert len(response.context["moderated_projects"]) == 10
    assert response.context["is_paginated"] is True
    assert response.context["page_obj"].paginator.count == 11
    assert b"moderation-dashboard__pagination" in response.content
    assert b'aria-current="page"' in response.content

    response_last_page = client.get(reverse("a4moderation:dashboard"), {"page": 2})

    assert len(response_last_page.context["moderated_projects"]) == 1


@pytest.mark.django_db
def test_dashboard_pagination_preserves_query_and_sort(
    client, user, project_factory, module_factory
):
    for index in range(11):
        project = project_factory(moderators=[user], name=f"Project {index}")
        module_factory(project=project)
    client.login(username=user.email, password="password")

    response = client.get(
        reverse("a4moderation:dashboard"),
        {"q": "Project", "sort": "name"},
    )

    assert response.status_code == 200
    html = response.content.decode()
    assert "page=2" in html
    assert "q=Project" in html
    assert "sort=name" in html


def test_design_page_range():
    paginator = Paginator(range(198), 1)
    ellipsis = paginator.ELLIPSIS

    assert get_design_page_range(paginator, 1) == [1, 2, 3, 4, 5, ellipsis, 198]
    assert get_design_page_range(paginator, 5) == [
        1,
        ellipsis,
        4,
        5,
        6,
        ellipsis,
        198,
    ]
    assert get_design_page_range(paginator, 100) == [
        1,
        ellipsis,
        99,
        100,
        101,
        ellipsis,
        198,
    ]
    assert get_design_page_range(paginator, 198) == [
        1,
        ellipsis,
        194,
        195,
        196,
        197,
        198,
    ]


@pytest.mark.django_db
def test_project_view_lists_ideas_and_comments(
    client, user, moderated_project, module_factory, comment_factory
):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module, name="My moderated idea")
    comment_factory(content_object=idea, comment="My moderated comment")
    client.login(username=user.email, password="password")

    response = client.get(
        reverse("a4moderation:project", kwargs={"project_pk": moderated_project.pk}),
        {"state": "all"},
    )

    assert response.status_code == 200
    assert "My moderated comment" in response.content.decode()
    assert "moderation-card__menu" in response.content.decode()


@pytest.mark.django_db
def test_project_view_shows_add_feedback_action_for_ideas(
    client, user, moderated_project, module_factory
):
    module = module_factory(project=moderated_project)
    IdeaFactory(module=module, name="An idea")
    client.login(username=user.email, password="password")

    with translation.override("en"):
        response = client.get(
            reverse(
                "a4moderation:project", kwargs={"project_pk": moderated_project.pk}
            ),
            {"state": "all"},
        )

    assert response.status_code == 200
    assert "Add feedback" in response.content.decode()


@pytest.mark.django_db
def test_project_view_only_shows_text_toggle_when_text_is_truncated(
    client, user, moderated_project, module_factory
):
    module = module_factory(project=moderated_project)
    IdeaFactory(
        module=module,
        name="Short idea",
        description="<p>Hello&nbsp;world</p>",
    )
    client.login(username=user.email, password="password")

    response = client.get(
        reverse("a4moderation:project", kwargs={"project_pk": moderated_project.pk}),
        {"state": "all"},
    )

    assert response.status_code == 200
    assert b"data-moderation-text-toggle" not in response.content

    IdeaFactory(
        module=module,
        name="Long idea",
        description="<p>" + "word " * 200 + "</p>",
    )
    response = client.get(
        reverse("a4moderation:project", kwargs={"project_pk": moderated_project.pk}),
        {"state": "all"},
    )

    assert response.status_code == 200
    assert b"data-moderation-text-toggle" in response.content


@pytest.mark.django_db
def test_filter_updates_toolbar_counts_and_keeps_content_type(
    client, user, moderated_project, module_factory, comment_factory
):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module, name="An idea")
    comment_factory(content_object=idea, comment="First comment")
    comment_factory(content_object=idea, comment="Second comment")
    client.login(username=user.email, password="password")

    response = client.get(
        reverse("a4moderation:project", kwargs={"project_pk": moderated_project.pk}),
        {"state": "all", "content_type": "comments", "ordering": "newest"},
        HTTP_HX_REQUEST="true",
    )

    html = response.content.decode()
    assert response.status_code == 200
    assert response.context["counts"]["all"] == 2
    assert 'hx-swap-oob="true"' in html
    assert "content_type=comments" in html
    assert "First comment" in html
    assert "Second comment" in html
    assert "An idea" not in html


@pytest.mark.django_db
def test_project_view_forbidden_for_non_moderator(client, user2, moderated_project):
    client.login(username=user2.email, password="password")

    response = client.get(
        reverse("a4moderation:project", kwargs={"project_pk": moderated_project.pk})
    )

    assert response.status_code == 403


@pytest.mark.django_db
def test_mark_idea_as_read(client, user, moderated_project, module_factory):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module, is_reviewed=False)
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-read",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "meinberlin_ideas.idea",
                "pk": idea.pk,
            },
        ),
        {"read": "1", "state": "all"},
        HTTP_HX_REQUEST="true",
    )

    idea.refresh_from_db()
    assert response.status_code == 200
    assert idea.is_reviewed is True


@pytest.mark.django_db
def test_moderation_link_in_navigation_for_moderator(client, user, moderated_project):
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    assert reverse("a4moderation:dashboard") in response.content.decode()


@pytest.mark.django_db
def test_group_member_sees_group_projects(client, user, group_factory, project_factory):
    group = group_factory()
    user.groups.add(group)
    group_project = project_factory(group=group)
    other_project = project_factory()
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    projects = list(response.context["moderated_projects"])
    assert group_project in projects
    assert other_project not in projects


@pytest.mark.django_db
def test_organisation_initiator_sees_organisation_projects(
    client, user, organisation, project_factory
):
    organisation.initiators.add(user)
    project = project_factory(organisation=organisation)
    other_project = project_factory()
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    projects = list(response.context["moderated_projects"])
    assert project in projects
    assert other_project not in projects


@pytest.mark.django_db
def test_save_feedback_from_dashboard(client, user, moderated_project, module_factory):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module, is_reviewed=False)
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-feedback",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "meinberlin_ideas.idea",
                "pk": idea.pk,
            },
        ),
        {
            "moderator_status": "ACCEPTED",
            "feedback_text": "Sehr gute Idee",
            "state": "unread",
        },
        HTTP_HX_REQUEST="true",
    )

    idea.refresh_from_db()
    assert response.status_code == 200
    assert "moderation-item-meinberlin_ideas_idea-{}".format(idea.pk) in (
        response.content.decode()
    )
    assert idea.moderator_status == "ACCEPTED"
    assert "Sehr gute Idee" in idea.moderator_feedback_text.feedback_text
    assert idea.is_reviewed is True


@pytest.mark.django_db
def test_mark_idea_as_resolved(client, user, moderated_project, module_factory):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module, is_resolved=False)
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-resolve",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "meinberlin_ideas.idea",
                "pk": idea.pk,
            },
        ),
        {"resolved": "1"},
        HTTP_HX_REQUEST="true",
    )

    idea.refresh_from_db()
    assert response.status_code == 200
    assert idea.is_resolved is True
    assert idea.resolved_at is not None


@pytest.mark.django_db
def test_delete_comment(
    client, user, moderated_project, module_factory, comment_factory
):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    comment = comment_factory(content_object=idea, comment="To be deleted")
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-delete",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "a4comments.comment",
                "pk": comment.pk,
            },
        ),
        {},
        HTTP_HX_REQUEST="true",
    )

    comment.refresh_from_db()
    assert response.status_code == 200
    assert comment.is_censored is True
    assert comment.comment == ""


@pytest.mark.django_db
def test_delete_idea(client, user, moderated_project, module_factory):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    report = Report.objects.create(
        content_object=idea, creator=user, description="Report"
    )
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-delete",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "meinberlin_ideas.idea",
                "pk": idea.pk,
            },
        ),
        {},
        HTTP_HX_REQUEST="true",
    )

    assert response.status_code == 200
    assert response.content == b""
    assert not idea.__class__.objects.filter(pk=idea.pk).exists()
    assert not Report.objects.filter(pk=report.pk).exists()


@pytest.mark.django_db
def test_feedback_for_comment_is_stored_as_child_comment(
    client, user, moderated_project, module_factory, comment_factory
):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    comment = comment_factory(content_object=idea, comment="Kommentar")
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-feedback",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "a4comments.comment",
                "pk": comment.pk,
            },
        ),
        {"feedback_text": "Antwort auf den Kommentar"},
        HTTP_HX_REQUEST="true",
    )

    comment.refresh_from_db()
    child = comment.child_comments.get()
    assert response.status_code == 200
    assert child.comment == "Antwort auf den Kommentar"
    assert child.creator == user
    assert comment.is_reviewed is True
    assert "Antwort auf den Kommentar" in response.content.decode()


@pytest.mark.django_db
def test_reply_is_listed_as_own_item(
    client, user, moderated_project, module_factory, comment_factory
):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    comment = comment_factory(content_object=idea, comment="Kommentar")
    child = comment.child_comments.create(
        creator=user,
        comment="Antwort auf den Kommentar",
    )
    client.login(username=user.email, password="password")

    response = client.get(
        reverse("a4moderation:project", kwargs={"project_pk": moderated_project.pk}),
        {"state": "all"},
    )

    items = {item["pk"]: item for item in response.context["items"]}
    assert child.pk in items
    assert items[child.pk]["is_reply"] is True
    assert items[child.pk]["can_delete"] is True
    assert items[child.pk]["can_edit_feedback"] is False
    assert items[child.pk]["parent"]["author"] == comment.creator.get_short_name()


@pytest.mark.django_db
def test_edit_comment(client, user, moderated_project, module_factory, comment_factory):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    comment = comment_factory(content_object=idea, comment="Alter Text")
    client.login(username=user.email, password="password")

    response = client.post(
        reverse(
            "a4moderation:item-edit",
            kwargs={
                "project_pk": moderated_project.pk,
                "item_type": "a4comments.comment",
                "pk": comment.pk,
            },
        ),
        {"comment": "Neuer Text"},
        HTTP_HX_REQUEST="true",
    )

    comment.refresh_from_db()
    assert response.status_code == 200
    assert comment.comment == "Neuer Text"


@pytest.mark.django_db
def test_dashboard_shows_report_count(client, user, moderated_project, module_factory):
    module = module_factory(project=moderated_project)
    idea = IdeaFactory(module=module)
    Report.objects.create(content_object=idea, creator=user, description="Report")
    client.login(username=user.email, password="password")

    response = client.get(reverse("a4moderation:dashboard"))

    project = list(response.context["moderated_projects"])[0]
    assert project.report_count == 1
