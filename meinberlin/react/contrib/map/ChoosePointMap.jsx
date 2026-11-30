import django from 'django'
import React, { useEffect, useRef, useState } from 'react'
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
  const [showOutsideBoundsError, setShowOutsideBoundsError] = useState(false)

  useEffect(() => {
    let observer
    let retry

    const setup = () => {
      const map = mapRef.current
      if (!map) {
        retry = window.setTimeout(setup, 100)
        return
      }

      map.invalidateSize()
      observer = new ResizeObserver(() => map.invalidateSize())
      observer.observe(map.getContainer())
    }

    setup()

    return () => {
      window.clearTimeout(retry)
      observer?.disconnect()
    }
  }, [])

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
        ref={mapRef}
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
