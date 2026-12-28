from html import unescape

import pytest

from meinberlin.apps.mapideas.forms import MapIdeaForm
from meinberlin.apps.maps.models import MapLayer


@pytest.mark.django_db
def test_point_widget_includes_active_layer(module, area_settings_factory):
    area_settings_factory(module=module)
    MapLayer.objects.create(
        module=module,
        name="Straßenbäume",
        service_url="https://gdi.berlin.de/services/wms/baumbestand",
        layer_name="strassenbaeume",
        title="Straßenbäume",
        attribution="GDI Berlin",
        is_active=True,
        opacity=50,
    )

    form = MapIdeaForm(module=module, settings_instance=module.settings_instance)
    assert "a4maps_react_choose_point.js" in form.media._js

    html = unescape(form["point"].as_widget())

    assert '"layer"' in html
    assert '"layers": "strassenbaeume"' in html
    assert '"opacity": 0.5' in html
    assert '"attribution": "GDI Berlin"' in html


@pytest.mark.django_db
def test_point_widget_without_layer(module, area_settings_factory):
    area_settings_factory(module=module)
    MapLayer.objects.create(
        module=module,
        name="Straßenbäume",
        service_url="https://gdi.berlin.de/services/wms/baumbestand",
        layer_name="strassenbaeume",
        title="Straßenbäume",
        is_active=False,
    )

    form = MapIdeaForm(module=module, settings_instance=module.settings_instance)
    html = unescape(form["point"].as_widget())

    assert '"layer"' not in html
