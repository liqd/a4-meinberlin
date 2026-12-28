import pytest
from django.urls import reverse

from adhocracy4.test.helpers import assert_template_response

HTMX = {"HX-Request": "true"}


@pytest.mark.django_db
def test_login_htmx_renders_fragment(client, login_url):
    response = client.get(login_url, headers=HTMX)
    assert response.status_code == 200
    assert_template_response(response, "account/login.html")
    assert b"<html" not in response.content


@pytest.mark.django_db
def test_login_htmx_success_sets_redirect_header(client, user, login_url):
    response = client.post(
        login_url,
        {"login": user.email, "password": "password"},
        headers=HTMX,
    )
    assert response.status_code == 204
    assert response.headers["HX-Redirect"]


@pytest.mark.django_db
def test_login_htmx_invalid_renders_fragment(client, user, login_url):
    response = client.post(
        login_url,
        {"login": user.email, "password": "wrong_password"},
        headers=HTMX,
    )
    assert response.status_code == 200
    assert_template_response(response, "account/login.html")


@pytest.mark.django_db
def test_signup_htmx_renders_fragment(client, signup_url):
    response = client.get(signup_url, headers=HTMX)
    assert response.status_code == 200
    assert b"<html" not in response.content
    assert b'id="signup-wizard"' in response.content
    assert b'hx-post="/accounts/signup/"' in response.content
    assert b'data-step="1"' in response.content


@pytest.mark.django_db
def test_signup_htmx_step_renders_partial(client, signup_url):
    response = client.post(
        signup_url,
        {
            "signup_step": "1",
            "email": "htmxstep@example.com",
            "username": "htmxstep",
        },
        headers=HTMX,
    )

    assert response.status_code == 200
    assert b"<html" not in response.content
    assert b'id="signup-wizard"' not in response.content
    assert b'data-step="2"' in response.content
    assert b'name="password1"' in response.content


@pytest.mark.django_db
def test_signup_htmx_success_renders_success_fragment(client, signup_url):
    response = client.post(
        signup_url,
        {
            "username": "htmxsignup",
            "email": "htmxsignup@example.com",
            "password1": "Longenough1!",
            "password2": "Longenough1!",
            "terms_of_use": "on",
            "captcha": "testpass:0",
        },
        headers=HTMX,
    )

    assert response.status_code == 200
    assert "HX-Redirect" not in response.headers
    assert b"signup-success__message" in response.content
    assert b"htmxsignup@example.com" in response.content


@pytest.mark.django_db
def test_signup_verification_sent_shows_new_design(client):
    session = client.session
    session["signup_email"] = "verification@example.com"
    session.save()

    response = client.get(reverse("account_email_verification_sent"))

    assert response.status_code == 200
    assert b"signup-success__message" in response.content
    assert b"verification@example.com" in response.content


@pytest.mark.django_db
def test_guest_htmx_renders_fragment(client):
    url = reverse("guest_create")
    response = client.get(url, headers=HTMX)
    assert response.status_code == 200
    assert_template_response(response, "meinberlin_users/guest_create.html")
    assert b"<html" not in response.content
