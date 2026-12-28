import pytest
from django.urls import reverse

from adhocracy4.test.helpers import assert_template_response
from adhocracy4.test.helpers import freeze_phase
from adhocracy4.test.helpers import redirect_target
from meinberlin.apps.ideas import models
from meinberlin.apps.ideas import phases
from meinberlin.test.helpers import GuestUserCreator


@pytest.mark.django_db
def test_anonymous_cannot_create_idea(client, phase_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        count = models.Idea.objects.all().count()
        assert count == 0
        response = client.get(url)
        assert response.status_code == 302
        assert redirect_target(response) == "account_login"


@pytest.mark.django_db
def test_user_can_create_idea_during_active_phase(
    client, phase_factory, user, category_factory
):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    category = category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})

    with freeze_phase(phase):
        count = models.Idea.objects.all().count()
        assert count == 0
        client.login(username=user.email, password="password")
        response = client.get(url)
        assert_template_response(response, "meinberlin_ideas/idea_create_form.html")
        idea = {
            "name": "Idea",
            "description": "description",
            "category": category.pk,
        }
        response = client.post(url, idea)
        assert response.status_code == 302
        assert redirect_target(response) == "idea-detail"
        assert response.url.endswith("?created=1")
        count = models.Idea.objects.all().count()
        assert count == 1


@pytest.mark.django_db
def test_user_cannot_create_idea_in_wrong_phase(client, phase_factory, user):
    phase = phase_factory(phase_content=phases.RatingPhase())
    module = phase.module
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        response = client.get(url)
        assert response.status_code == 302
        client.login(username=user.email, password="password")
        response = client.get(url)
        assert response.status_code == 403


@pytest.mark.django_db
def test_admin_can_create_idea_in_wrong_phase(
    client, phase_factory, category_factory, admin
):
    phase = phase_factory(phase_content=phases.RatingPhase())
    module = phase.module
    category = category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        client.login(username=admin.email, password="password")
        response = client.get(url)
        assert_template_response(response, "meinberlin_ideas/idea_create_form.html")
        idea = {
            "name": "Idea",
            "description": "description",
            "category": category.pk,
        }
        response = client.post(url, idea)
        assert response.status_code == 302
        assert redirect_target(response) == "idea-detail"
        count = models.Idea.objects.all().count()
        assert count == 1


@pytest.mark.django_db
def test_idea_contact_can_be_skipped(client, phase_factory, user, category_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    category = category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        idea = {
            "name": "Idea",
            "description": "description",
            "category": category.pk,
            "allow_contact": False,
        }
        response = client.post(url, idea)
        assert response.status_code == 302
        assert redirect_target(response) == "idea-detail"
        idea = models.Idea.objects.get()
        assert idea.allow_contact is False
        assert idea.contact_email == ""


@pytest.mark.django_db
def test_idea_contact_with_account_email(client, phase_factory, user, category_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    category = category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        idea = {
            "name": "Idea",
            "description": "description",
            "category": category.pk,
            "allow_contact": True,
            "contact_email_0": user.email,
            "contact_phone": "0123456789",
            "contact_storage_consent": True,
        }
        response = client.post(url, idea)
        assert response.status_code == 302
        assert redirect_target(response) == "idea-detail"
        idea = models.Idea.objects.get()
        assert idea.allow_contact is True
        assert idea.contact_email == user.email
        assert idea.contact_phone == "0123456789"


@pytest.mark.django_db
def test_idea_contact_with_custom_email(client, phase_factory, user, category_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    category = category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        custom_email = "custom@example.com"
        idea = {
            "name": "Idea",
            "description": "description",
            "category": category.pk,
            "allow_contact": True,
            "contact_email_0": "other",
            "contact_email_1": custom_email,
            "contact_phone": "",
            "contact_storage_consent": True,
        }
        response = client.post(url, idea)
        assert response.status_code == 302
        assert redirect_target(response) == "idea-detail"
        idea = models.Idea.objects.get()
        assert idea.allow_contact is True
        assert idea.contact_email == custom_email


@pytest.mark.django_db
def test_guest_create_view_hides_contact_info(client, phase_factory, category_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    project = module.project
    project.allow_guest_users = True
    project.save()
    category = category_factory(module=module)
    guest = GuestUserCreator().create_guest_user()
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})

    with freeze_phase(phase):
        client.force_login(guest)
        response = client.get(url)
        assert_template_response(response, "meinberlin_ideas/idea_create_form.html")
        form = response.context["form"]
        for field in (
            "allow_contact",
            "contact_email",
            "contact_phone",
            "contact_storage_consent",
        ):
            assert field not in form.fields
        html = response.content.decode()
        assert "Contact Information" not in html
        assert "Contact information" not in html
        assert html.count('data-step-wizard-step="') == 2

        response = client.post(
            url,
            {
                "name": "Guest idea",
                "description": "description",
                "category": category.pk,
                "allow_contact": True,
                "contact_email": "guest-contact@example.com",
                "contact_storage_consent": True,
            },
        )
        assert response.status_code == 302
        assert redirect_target(response) == "idea-detail"
        idea = models.Idea.objects.get()
        assert idea.creator == guest
        assert idea.allow_contact is False
        assert idea.contact_email == ""
        assert idea.contact_phone == ""


@pytest.mark.django_db
def test_idea_contact_requires_consent(client, phase_factory, user, category_factory):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    category = category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        idea = {
            "name": "Idea",
            "description": "description",
            "category": category.pk,
            "allow_contact": True,
            "contact_email_0": user.email,
            "contact_storage_consent": False,
        }
        response = client.post(url, idea)
        assert response.status_code == 200
        assert models.Idea.objects.all().count() == 0


@pytest.mark.django_db
def test_create_view_renders_multistep_wizard(
    client, phase_factory, user, category_factory
):
    phase = phase_factory(phase_content=phases.IssuePhase())
    module = phase.module
    category_factory(module=module)
    url = reverse("meinberlin_ideas:idea-create", kwargs={"module_slug": module.slug})
    with freeze_phase(phase):
        client.login(username=user.email, password="password")
        response = client.get(url)
        assert response.status_code == 200
        html = response.content.decode()
        assert "data-step-wizard" in html
        assert 'data-step-wizard-step="1"' in html
        assert 'data-step-wizard-step="2"' in html
        assert 'data-step-wizard-step="3"' in html
        # Ideas without a map do not have a location step.
        assert 'data-step-wizard-step="4"' not in html
        assert "data-step-wizard-progress" in html
        assert "data-step-wizard-status" in html
        assert "data-step-wizard-next" in html
        assert "data-step-wizard-submit" in html
        # Progressive enhancement: the next button starts hidden and the submit
        # button stays available when no JavaScript runs.
        assert 'class="button d-none" data-step-wizard-next' in html
        assert 'class="button" data-step-wizard-submit' in html
        assert "data-step-wizard-back-link" in html
        assert (
            '<fieldset class="step-wizard__step" data-step-wizard-step="1" aria-label="'
            in html
        )
