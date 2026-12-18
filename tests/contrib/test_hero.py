import pytest
from django.template.loader import render_to_string
from django.utils.safestring import mark_safe


def render_hero(content):
    return render_to_string(
        "meinberlin_contrib/components/hero.html",
        {"content": content, "show_buttons": False},
    )


@pytest.mark.django_db
def test_hero_escapes_plain_project_description(project_factory):
    project = project_factory(
        description='<script>alert("xss")</script><img src=x onerror=alert(1)>'
    )

    html = render_hero(project)

    assert "<script>" not in html
    assert "<img src=x onerror=" not in html
    assert "&lt;script&gt;" in html
    assert "&lt;img src=x onerror=alert(1)&gt;" in html


@pytest.mark.django_db
def test_hero_keeps_safe_description_markup(project_factory):
    # Plans replace the description with a SafeString produced by linebreaksbr,
    # so removing |safe from the template must not escape that markup.
    project = project_factory()
    project.description = mark_safe("line one<br>line two")

    html = render_hero(project)

    assert "line one<br>line two" in html
