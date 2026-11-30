import django from 'django'
import L from 'leaflet'
import React, { useCallback, useEffect, useRef, useState } from 'react'
import AddressSearch from 'adhocracy4/adhocracy4/maps_react/static/a4maps_react/AddressSearch'
import AddMarkerControl from 'adhocracy4/adhocracy4/maps_react/static/a4maps_react/AddMarkerControl'
import Alert from 'adhocracy4/adhocracy4/static/Alert'
import Map from './Map'

const translations = {
  outsideBounds: django.gettext('The chosen address is outside this map\'s bounds. Please choose another one.'),
  showMyLocation: django.gettext('Show my location')
}

/**
 * Choose-point map with the address search and the "show my location" action
 * from the design. The geolocation itself is handled by the shared
 * ShowMyLocationControl inside the map; this component only adds the labelled
 * button and forwards the found position to the point marker.
 */
const ChoosePointMap = ({ BaseMap = Map, apiUrl, input, ...mapProps }) => {
  const mapRef = useRef(null)
  const controlRef = useRef(null)
  const [map, setMap] = useState(null)
  const [showOutsideBoundsError, setShowOutsideBoundsError] = useState(false)

  // The map ref is only set after the shared Map component created the Leaflet
  // map, which happens after this component's effects ran. Keep the instance in
  // state as well so the view fix below can run as soon as it is available.
  const setMapRef = useCallback((node) => {
    mapRef.current = node
    setMap(node)
  }, [])

  // The step wizard hides the inactive steps. React can mount the map while
  // its step is still hidden, so Leaflet fits the project polygon into a 0x0
  // container and ends up at zoom 0. Re-fit once the container has a real
  // size, otherwise the map only shows the world map at zoom 0.
  useEffect(() => {
    if (!map) {
      return
    }

    const container = map.getContainer()
    const observer = new ResizeObserver(() => {
      if (!container.clientWidth || !container.clientHeight) {
        return
      }
      observer.disconnect()
      map.invalidateSize()
      if (mapProps.polygon) {
        const bounds = L.geoJSON(mapProps.polygon).getBounds()
        if (bounds.isValid()) {
          map.fitBounds(bounds)
        }
      }
    })
    observer.observe(container)
    return () => observer.disconnect()
  }, [map, mapProps.polygon])

  const flyToCoordinates = (coordinates) => {
    const map = mapRef.current
    if (map) {
      map.getContainer().scrollIntoView({ behavior: 'smooth', block: 'center' })
      map.flyTo(coordinates, 18)
    }
  }

  const handleShowMyLocation = (latlng) => {
    if (controlRef.current) {
      setShowOutsideBoundsError(!controlRef.current.updateMarker(latlng))
    }
  }

  const handleShowMyLocationClick = () => {
    const container = mapRef.current?.getContainer()
    const button = container?.querySelector('.a4-show-my-location__button')
    button?.click()
  }

  return (
    <div className="a4-choose-point-map">
      <div className="a4-choose-point-map__search">
        <AddressSearch
          apiUrl={apiUrl}
          onSelectAddress={(feature) => {
            if (controlRef.current && controlRef.current.updateMarker({
              lat: feature.geometry.coordinates[1],
              lng: feature.geometry.coordinates[0]
            })) {
              setShowOutsideBoundsError(false)
              flyToCoordinates(feature.geometry.coordinates.toReversed())
            } else {
              setShowOutsideBoundsError(true)
            }
          }}
          onChangeInput={() => {
            if (showOutsideBoundsError) {
              setShowOutsideBoundsError(false)
            }
          }}
        />
        <button
          type="button"
          className="btn btn--transparent-bordered a4-choose-point-map__location"
          onClick={handleShowMyLocationClick}
        >
          <i className="fas fa-location-crosshairs" aria-hidden="true" />
          {translations.showMyLocation}
        </button>
      </div>
      {showOutsideBoundsError && <Alert type="danger" message={translations.outsideBounds} />}
      <BaseMap
        {...mapProps}
        ref={setMapRef}
        id="choose-point"
        onShowMyLocation={handleShowMyLocation}
      >
        <AddMarkerControl
          point={mapProps.point}
          input={input}
          markerConstraints={mapProps.polygon}
          onDragEnd={() => setShowOutsideBoundsError(false)}
          ref={controlRef}
        />
      </BaseMap>
    </div>
  )
}

export default ChoosePointMap
