import React from 'react'
import { render } from '@testing-library/react'
import ChoosePointMap from '../ChoosePointMap'

const invalidateSize = jest.fn()
const fitBounds = jest.fn()
let resizeCallback

jest.mock('../Map', () => ({
  __esModule: true,
  default: () => null
}))

jest.mock('adhocracy4/adhocracy4/maps_react/static/a4maps_react/AddressSearch', () => ({
  __esModule: true,
  default: () => <div data-testid="address-search" />
}))

jest.mock('adhocracy4/adhocracy4/maps_react/static/a4maps_react/AddMarkerControl', () => ({
  __esModule: true,
  default: () => <div data-testid="add-marker-control" />
}))

jest.mock('adhocracy4/adhocracy4/static/Alert', () => ({
  __esModule: true,
  default: () => <div data-testid="alert" />
}))

const container = document.createElement('div')
const polygon = { type: 'Polygon', coordinates: [[[13.3, 52.4], [13.5, 52.4], [13.5, 52.6], [13.3, 52.4]]] }

const map = {
  getContainer: () => container,
  invalidateSize,
  fitBounds,
  flyTo: jest.fn()
}

const BaseMap = React.forwardRef(function BaseMap (props, ref) {
  React.useImperativeHandle(ref, () => map)
  return <div data-testid="base-map" />
})

const setContainerSize = (width, height) => {
  Object.defineProperty(container, 'clientWidth', { configurable: true, value: width })
  Object.defineProperty(container, 'clientHeight', { configurable: true, value: height })
}

describe('ChoosePointMap', () => {
  beforeEach(() => {
    jest.clearAllMocks()
    resizeCallback = undefined
    global.ResizeObserver = class {
      constructor (callback) {
        resizeCallback = callback
      }

      observe () {}

      disconnect () {}
    }
    setContainerSize(0, 0)
  })

  test('fits the polygon once the hidden map container gets a size', () => {
    const { getByTestId } = render(
      <ChoosePointMap
        BaseMap={BaseMap}
        apiUrl="/api/geodata/search"
        input={null}
        polygon={polygon}
      />
    )
    expect(getByTestId('base-map')).toBeTruthy()

    // The step wizard hides the map on mount, so nothing happens yet.
    resizeCallback()
    expect(invalidateSize).not.toHaveBeenCalled()
    expect(fitBounds).not.toHaveBeenCalled()

    setContainerSize(400, 300)
    resizeCallback()
    expect(invalidateSize).toHaveBeenCalledTimes(1)
    expect(fitBounds).toHaveBeenCalledTimes(1)
  })
})
