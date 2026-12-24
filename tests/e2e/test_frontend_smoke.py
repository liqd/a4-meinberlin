import pytest
from django.urls import reverse

from meinberlin.test.factories import UserFactory
from meinberlin.test.factories.plans import PlanFactory


@pytest.mark.e2e
def test_plan_overview_loads_without_runtime_errors(
    page,
    live_server,
    stub_external_requests,
    browser_errors,
    seed,
):
    seed(PlanFactory, title="Alpha neighbourhood plan")

    response = page.goto(
        f"{live_server.url}{reverse('meinberlin_plans:plan-list')}",
        wait_until="load",
    )
    assert response.ok
    page.locator('[data-map="plans"] .leaflet-container').wait_for(timeout=15000)

    jquery_state = page.evaluate("""() => ({
            jqueryType: typeof window.jQuery,
            select2: Boolean(
                window.jQuery &&
                window.jQuery.fn &&
                window.jQuery.fn.select2
            )
        })""")
    assert jquery_state == {"jqueryType": "function", "select2": True}
    assert browser_errors == []


@pytest.mark.e2e
def test_kiezradar_loads_without_runtime_or_csp_errors(
    page,
    live_server,
    stub_external_requests,
    browser_errors,
    seed,
    e2e_login,
):
    user = seed(UserFactory)
    kiezradar_url = reverse("kiezradar_new")
    e2e_login(user, next_url=kiezradar_url)

    response = page.goto(
        f"{live_server.url}{kiezradar_url}",
        wait_until="load",
    )
    assert response.ok
    slider = page.locator(".kiezradar__controls--tablet #radius")
    slider.wait_for(timeout=15000)
    page.locator(".kiezradar__map .leaflet-container").wait_for(timeout=15000)

    slider_background = slider.evaluate("element => element.style.background")
    assert "linear-gradient" in slider_background
    assert browser_errors == []
