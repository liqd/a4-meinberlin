import json
from collections import OrderedDict

from django.conf import settings
from django.contrib.gis.geos import Point
from django.contrib.staticfiles import finders
from django.core.exceptions import ImproperlyConfigured
from django.forms.widgets import Widget
from django.template import loader

from adhocracy4.maps_react.widgets import MapChoosePointWidget
from meinberlin.apps.maps.models import MapPreset
from meinberlin.apps.maps.models import MapPresetCategory


class MapChoosePolygonWithPresetWidget(Widget):
    class Media:
        js = ("map_layers_dashboard.js", "a4maps_choose_polygon.js")

        css = {"all": ["a4maps_choose_polygon.css"]}

    def get_presets(self, category):
        presets = MapPreset.objects.filter(category=category)

        return [
            {"name": preset.name, "polygon": json.dumps(preset.polygon)}
            for preset in presets
        ]

    def render(self, name, value, attrs, renderer=None):
        presets_uncategorized = self.get_presets(None)
        preset_categories = [
            (category.name, self.get_presets(category))
            for category in MapPresetCategory.objects.all()
        ]

        use_vector_map = 0
        mapbox_token = ""
        omt_token = ""
        attribution = ""

        if hasattr(settings, "A4_MAP_ATTRIBUTION"):
            attribution = settings.A4_MAP_ATTRIBUTION

        if hasattr(settings, "A4_USE_VECTORMAP") and settings.A4_USE_VECTORMAP:
            use_vector_map = 1

        if hasattr(settings, "A4_MAPBOX_TOKEN"):
            mapbox_token = settings.A4_MAPBOX_TOKEN

        if hasattr(settings, "A4_OPENMAPTILES_TOKEN"):
            omt_token = settings.A4_OPENMAPTILES_TOKEN

        context = {
            "baseurl": settings.A4_MAP_BASEURL,
            "usevectormap": use_vector_map,
            "mapbox_token": mapbox_token,
            "omt_token": omt_token,
            "attribution": attribution,
            "bbox": json.dumps(settings.A4_MAP_BOUNDING_BOX),
            "name": name,
            "polygon": value,
            "presets_uncategorized": presets_uncategorized,
            "preset_categories": preset_categories,
        }

        return loader.render_to_string(
            "meinberlin_maps/map_choose_polygon_with_preset_widget.html", context
        )


class MapChoosePointWithLayerWidget(MapChoosePointWidget):
    """Map point widget that also draws the module's active GDI layer.

    The stock adhocracy4 widget builds its map settings without a ``layer``,
    so maps on submission pages would not show the layer selected in the
    dashboard. This widget renders the same point input but feeds the map
    settings through :func:`get_map_settings_with_layer`.
    """

    def __init__(self, module, attrs=None):
        self.module = module
        super().__init__(polygon=module.settings_instance.polygon, attrs=attrs)

    def render(self, name, value, attrs, renderer=None):
        if not finders.find("a4maps_react_choose_point.js"):
            raise ImproperlyConfigured(
                "Configure your frontend build tool to generate "
                "a4maps_react_choose_point.js."
            )

        context = {
            "module": self.module,
            "name": name,
            "polygon": self.polygon,
        }

        if value != "null" and value:
            point = value
            if isinstance(point, Point):
                feature = OrderedDict(
                    {"type": "Feature", "geometry": json.loads(point.geojson)}
                )
                if self.geo_json_properties:
                    feature["properties"] = self.geo_json_properties
                point = json.dumps(feature)
            context["point"] = point

        return loader.render_to_string(
            "a4maps_react/map_choose_point_widget_with_layer.html", context
        )
