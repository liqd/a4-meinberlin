import pytest
from bs4 import BeautifulSoup
from django.conf import settings
from django.test import override_settings
from django.urls import reverse

from meinberlin.apps.users.models import User


@pytest.mark.django_db
def test_signup_renders_first_step(client):
    resp = client.get(reverse("account_signup"))
    assert resp.status_code == 200

    soup = BeautifulSoup(resp.content, "html.parser")
    block = soup.select_one("#signup-wizard")
    assert block is not None
    step = block.select_one("[data-step]")
    assert step["data-step"] == "1"
    assert step.select_one(".step-wizard__segment.is-active")
    assert not step.select_one(".signup-wizard__back")
    step_label = step.select_one(".signup-step__top .a4-sr-only").get_text()
    assert "1" in step_label
    assert "3" in step_label

    form = step.find("form")
    assert form is not None
    assert form["hx-post"] == reverse("account_signup")
    assert form["hx-target"] == "#signup-wizard"
    assert form.find(attrs={"name": "email"})
    assert form.find(attrs={"name": "username"})
    assert not form.find(attrs={"name": "password1"})
    assert not form.find(attrs={"name": "terms_of_use"})


@pytest.mark.django_db
def test_signup_wizard_moves_to_password_step(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "mail@example.com",
            "username": "dauser",
        },
    )
    assert resp.status_code == 200

    soup = BeautifulSoup(resp.content, "html.parser")
    step = soup.select_one("#signup-wizard [data-step]")
    assert step["data-step"] == "2"
    assert step.find(attrs={"name": "password1"})
    assert step.find(attrs={"name": "password2"})
    assert step.find(attrs={"data-password-criteria": True})
    username = step.find("input", {"name": "username", "type": "hidden"})
    assert username is not None
    assert username["value"] == "dauser"
    step_label = step.select_one(".signup-step__top .a4-sr-only").get_text()
    assert "2" in step_label
    assert "3" in step_label
    back = step.find("a", class_="signup-wizard__back")
    assert back is not None
    assert back["href"].endswith("?step=1")


@pytest.mark.django_db
def test_signup_password_error_keeps_username_for_criteria(client):
    client.post(
        reverse("account_signup"),
        {"signup_step": "1", "email": "mail@example.com", "username": "dauser"},
    )
    resp = client.post(
        reverse("account_signup"),
        {
            "signup_step": "2",
            "password1": "Longenough1!",
            "password2": "Different1!",
        },
    )
    assert resp.status_code == 200

    soup = BeautifulSoup(resp.content, "html.parser")
    step = soup.select_one('#signup-wizard [data-step="2"]')
    username = step.find("input", {"name": "username", "type": "hidden"})
    assert username["value"] == "dauser"


@pytest.mark.django_db
def test_signup_footer_keeps_next_parameter(client):
    resp = client.get(reverse("account_signup") + "?next=/projects/")
    assert resp.status_code == 200

    soup = BeautifulSoup(resp.content, "html.parser")
    footer_links = soup.select(".narrow-wrapper__footer a")
    assert any("next=%2Fprojects%2F" in a["href"] for a in footer_links)


@pytest.mark.django_db
def test_signup_renders_server_errors_inside_their_step(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "password1": "Longenough1!",
            "password2": "Longenough1!",
            "captcha": "testpass:0",
        },
    )

    soup = BeautifulSoup(resp.content, "html.parser")
    step_three = soup.select_one('[data-step="3"]')
    assert step_three.select_one(".errorlist, .alert--danger")
    assert step_three.find(attrs={"name": "terms_of_use"}).get("aria-invalid") == "true"


@pytest.mark.django_db
def test_signup_renders_password_criteria(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "mail@example.com",
            "username": "dauser",
        },
    )
    assert resp.status_code == 200
    content = resp.content.decode()
    assert "data-password-criteria" in content
    assert 'id="id_password1_criteria"' in content
    assert 'data-password-input="#id_password1"' in content
    assert 'data-criterion="length"' in content
    assert 'data-criterion="username"' in content
    assert 'data-criterion="categories"' in content


@pytest.mark.django_db
def test_signup_final_step_carries_staged_credentials(client):
    client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "staged@example.com",
            "username": "stageduser",
        },
    )
    resp = client.post(
        reverse("account_signup"),
        {
            "signup_step": "2",
            "password1": "Longenough1!",
            "password2": "Longenough1!",
        },
    )
    assert resp.status_code == 200

    wizard_data = client.session["signup_wizard"]
    assert "password1" not in wizard_data
    assert "password2" not in wizard_data

    soup = BeautifulSoup(resp.content, "html.parser")
    step_three = soup.select_one('[data-step="3"]')
    hidden_email = step_three.find("input", {"name": "email", "type": "hidden"})
    hidden_username = step_three.find("input", {"name": "username", "type": "hidden"})
    assert hidden_email["value"] == "staged@example.com"
    assert hidden_username["value"] == "stageduser"
    assert step_three.find("input", {"name": "password1", "type": "hidden"})
    assert step_three.find("input", {"name": "password2", "type": "hidden"})

    response = client.post(
        reverse("account_signup"),
        {
            "signup_step": "3",
            "email": hidden_email["value"],
            "username": hidden_username["value"],
            "password1": "Longenough1!",
            "password2": "Longenough1!",
            "terms_of_use": "on",
            "captcha": "testpass:0",
        },
    )

    assert response.status_code == 302
    user = User.objects.get()
    assert user.email == "staged@example.com"
    assert user.username == "stageduser"
    assert user.check_password("Longenough1!")


@pytest.mark.django_db
def test_signup_final_step_keeps_its_own_identity(client):
    client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "first@example.com",
            "username": "firstuser",
        },
    )
    resp = client.post(
        reverse("account_signup"),
        {
            "signup_step": "2",
            "password1": "Longenough1!",
            "password2": "Longenough1!",
        },
    )
    soup = BeautifulSoup(resp.content, "html.parser")
    step_three = soup.select_one('[data-step="3"]')
    hidden_email = step_three.find("input", {"name": "email", "type": "hidden"})
    hidden_username = step_three.find("input", {"name": "username", "type": "hidden"})

    # Another tab overwrites the identity staged in the shared session.
    client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "second@example.com",
            "username": "seconduser",
        },
    )

    response = client.post(
        reverse("account_signup"),
        {
            "signup_step": "3",
            "email": hidden_email["value"],
            "username": hidden_username["value"],
            "password1": "Longenough1!",
            "password2": "Longenough1!",
            "terms_of_use": "on",
            "captcha": "testpass:0",
        },
    )

    assert response.status_code == 302
    user = User.objects.get()
    assert user.email == "first@example.com"
    assert user.username == "firstuser"


@pytest.mark.django_db
def test_signup_footer_keeps_next_after_back(client):
    client.get(reverse("account_signup") + "?next=/projects/")
    client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "mail@example.com",
            "username": "dauser",
        },
    )

    resp = client.get(reverse("account_signup") + "?step=2")
    assert resp.status_code == 200
    soup = BeautifulSoup(resp.content, "html.parser")
    footer_links = soup.select(".narrow-wrapper__footer a")
    assert any("next=%2Fprojects%2F" in a["href"] for a in footer_links)


@pytest.mark.django_db
def test_signup_pipeline_resets_expired_staged_data(client):
    client.post(
        reverse("account_signup"),
        {
            "signup_step": "1",
            "email": "expired@example.com",
            "username": "expireduser",
        },
    )

    session = client.session
    wizard_data = session["signup_wizard"]
    wizard_data["staged_at"] = 0
    session["signup_wizard"] = wizard_data
    session.save()

    resp = client.get(reverse("account_signup") + "?step=2")
    assert resp.status_code == 200
    soup = BeautifulSoup(resp.content, "html.parser")
    assert soup.select_one("#signup-wizard [data-step]")["data-step"] == "1"


@pytest.mark.django_db
def test_signup_user_notifications_checked(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "get_newsletters": "on",
            "get_notifications": "on",
            "password1": "password",
            "password2": "password",
            "terms_of_use": "on",
            "captcha": "testpass:0",
        },
    )
    assert resp.status_code == 302
    user = User.objects.get()
    assert user.notification_settings.email_newsletter
    assert user.notification_settings.notify_creator


@pytest.mark.django_db
def test_signup_user_newsletter_checked(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "get_newsletters": "on",
            "password1": "password",
            "password2": "password",
            "terms_of_use": "on",
            "captcha": "testpass:0",
        },
    )
    assert resp.status_code == 302
    user = User.objects.get()
    assert user.notification_settings.email_newsletter
    assert not user.notification_settings.notify_creator


@pytest.mark.django_db
def test_signup_user_newsletter_not_checked(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "password1": "password",
            "password2": "password",
            "terms_of_use": "on",
            "captcha": "testpass:0",
        },
    )
    assert resp.status_code == 302
    user = User.objects.get()
    assert not user.notification_settings.email_newsletter


@pytest.mark.django_db
def test_signup_user_unchecked_terms_of_use(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "password1": "password",
            "password2": "password",
            "captcha": "testpass:0",
        },
    )
    assert User.objects.count() == 0
    assert not resp.context["form"].is_valid()
    assert list(resp.context["form"].errors.keys()) == ["terms_of_use"]


@override_settings()
@pytest.mark.django_db
def test_signup_user_without_captcha(client):
    del settings.CAPTCHA_URL
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "get_newsletters": "on",
            "password1": "password",
            "password2": "password",
            "terms_of_use": "on",
        },
    )
    assert resp.status_code == 302
    user = User.objects.get()
    assert user.notification_settings.email_newsletter


@override_settings()
@pytest.mark.django_db
def test_signup_user_with_captcha_url_as_empty_string(client):
    settings.CAPTCHA_URL = ""
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "dauser",
            "email": "mail@example.com",
            "get_newsletters": "on",
            "password1": "password",
            "password2": "password",
            "terms_of_use": "on",
        },
    )
    assert resp.status_code == 302
    user = User.objects.get()
    assert user.notification_settings.email_newsletter


@override_settings(
    A4_CAPTCHA_TYPE="cap",
    A4_CAP_CAPTCHA_ENDPOINT="https://cap.example.com/sitekey/",
    A4_CAP_CAPTCHA_SECRET="secret",
    A4_CAP_CAPTCHA_WIDGET_URL="https://cdn.jsdelivr.net/npm/cap-widget@0.1.63",
)
def test_signup_form_uses_cap_widget():
    from adhocracy4.captcha.widgets import CapCaptchaWidget
    from meinberlin.apps.users.forms import TermsSignupForm

    form = TermsSignupForm()

    assert "captcha" in form.fields
    assert isinstance(form.fields["captcha"].widget, CapCaptchaWidget)


@override_settings(
    A4_CAPTCHA_TYPE="cap",
    A4_CAP_CAPTCHA_ENDPOINT="",
    A4_CAP_CAPTCHA_SECRET="",
    A4_CAP_CAPTCHA_WIDGET_URL="",
)
def test_signup_form_removes_captcha_when_cap_is_not_configured():
    from meinberlin.apps.users.forms import TermsSignupForm

    form = TermsSignupForm()

    assert "captcha" not in form.fields


@override_settings(
    A4_CAPTCHA_TYPE="cap",
    A4_CAP_CAPTCHA_ENDPOINT="https://cap.example.com/sitekey/",
    A4_CAP_CAPTCHA_SECRET="secret",
    A4_CAP_CAPTCHA_WIDGET_URL="https://cdn.jsdelivr.net/npm/cap-widget@0.1.63",
)
@pytest.mark.django_db
def test_signup_with_cap_captcha(client):
    resp = client.post(
        reverse("account_signup"),
        {
            "username": "capuser",
            "email": "cap@example.com",
            "password1": "password",
            "password2": "password",
            "terms_of_use": "on",
            "captcha": "testpass",
        },
    )

    assert resp.status_code == 302
    assert User.objects.filter(username="capuser").exists()


@override_settings(
    A4_CAPTCHA_TYPE="cap",
    A4_CAP_CAPTCHA_ENDPOINT="",
    A4_CAP_CAPTCHA_SECRET="",
    A4_CAP_CAPTCHA_WIDGET_URL="",
)
def test_cap_startup_check_rejects_incomplete_config():
    from django.core.exceptions import ImproperlyConfigured

    from meinberlin.apps.captcha.checks import ensure_cap_captcha_configured

    with pytest.raises(ImproperlyConfigured):
        ensure_cap_captcha_configured()


@override_settings(
    A4_CAPTCHA_TYPE="cap",
    A4_CAP_CAPTCHA_ENDPOINT="https://cap.example.com/sitekey/",
    A4_CAP_CAPTCHA_SECRET="secret",
    A4_CAP_CAPTCHA_WIDGET_URL="https://cdn.jsdelivr.net/npm/cap-widget@0.1.63",
)
def test_cap_startup_check_accepts_complete_config():
    from meinberlin.apps.captcha.checks import ensure_cap_captcha_configured

    ensure_cap_captcha_configured()
