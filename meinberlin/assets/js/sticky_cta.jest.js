import { init } from './sticky_cta'

let createdObservers = []
let originalIntersectionObserver

class MockIntersectionObserver {
  constructor (callback, options) {
    this.callback = callback
    this.options = options
    this.targets = []
    this.disconnected = false
    createdObservers.push(this)
  }

  observe (target) {
    this.targets.push(target)
  }

  disconnect () {
    this.disconnected = true
  }

  trigger (entries) {
    this.callback(entries)
  }
}

function rect (top, bottom) {
  return {
    top,
    bottom,
    left: 0,
    right: 100,
    width: 100,
    height: bottom - top,
    x: 0,
    y: top
  }
}

function setSourceVisibility (source, visible) {
  source.getBoundingClientRect = jest.fn(function () {
    return visible ? rect(10, 50) : rect(-100, -20)
  })
}

function buildPage ({
  bar = true,
  sources = 1,
  sourceVisible = true
} = {}) {
  const sourceMarkup = Array.from({ length: sources }, function (_, index) {
    return '<a href="/create" data-sticky-cta-source="' + index + '">Submit idea</a>'
  }).join('')
  document.body.innerHTML = `
    <main>
      <div class="phase-info">${sourceMarkup}</div>
      ${bar ? '<aside data-sticky-cta>Participate</aside>' : ''}
    </main>
  `
  const sourceElements = Array.from(document.querySelectorAll('[data-sticky-cta-source]'))
  sourceElements.forEach(function (source) {
    setSourceVisibility(source, sourceVisible)
  })
  return {
    bar: document.querySelector('[data-sticky-cta]'),
    sources: sourceElements
  }
}

describe('sticky CTA visibility', () => {
  beforeEach(() => {
    createdObservers = []
    originalIntersectionObserver = window.IntersectionObserver
    window.IntersectionObserver = MockIntersectionObserver
    document.body.innerHTML = ''
  })

  afterEach(() => {
    if (originalIntersectionObserver) {
      window.IntersectionObserver = originalIntersectionObserver
    } else {
      delete window.IntersectionObserver
    }
  })

  it('hides the bottom bar while the top CTA is visible', () => {
    const { bar, sources } = buildPage({ sourceVisible: true })

    init(document)
    const observer = createdObservers[0]

    expect(bar.hidden).toBe(true)
    expect(observer.targets).toEqual(sources)
    expect(observer.options).toEqual({ threshold: 0 })
  })

  it('shows the bottom bar when the top CTA is already out of view', () => {
    const { bar } = buildPage({ sourceVisible: false })

    init(document)

    expect(bar.hidden).toBe(false)
  })

  it('updates the bottom bar when the top CTA leaves and re-enters view', () => {
    const { bar, sources } = buildPage({ sourceVisible: true })

    init(document)
    const observer = createdObservers[0]
    expect(bar.hidden).toBe(true)

    observer.trigger([{ target: sources[0], isIntersecting: false }])
    expect(bar.hidden).toBe(false)

    observer.trigger([{ target: sources[0], isIntersecting: true }])
    expect(bar.hidden).toBe(true)
  })

  it('keeps the bar hidden while any top CTA source remains visible', () => {
    const { bar, sources } = buildPage({ sources: 2, sourceVisible: true })

    init(document)
    const observer = createdObservers[0]
    observer.trigger([
      { target: sources[0], isIntersecting: false },
      { target: sources[1], isIntersecting: true }
    ])
    expect(bar.hidden).toBe(true)

    observer.trigger([{ target: sources[1], isIntersecting: false }])
    expect(bar.hidden).toBe(false)
  })

  it('leaves the bar visible when there is no top CTA source', () => {
    const { bar } = buildPage({ sources: 0 })

    const observer = init(document)

    expect(bar.hidden).toBe(false)
    expect(observer).toBeNull()
  })

  it('leaves the bar visible when IntersectionObserver is unavailable', () => {
    delete window.IntersectionObserver
    const { bar } = buildPage({ sourceVisible: true })
    bar.hidden = false

    const observer = init(document)

    expect(bar.hidden).toBe(false)
    expect(observer).toBeNull()
  })

  it('does nothing when no sticky bar is rendered', () => {
    buildPage({ bar: false })

    expect(init(document)).toBeNull()
  })

  it('disconnects the previous observer when reinitializing', () => {
    buildPage({ sourceVisible: true })
    const firstObserver = init(document)

    buildPage({ sourceVisible: true })
    init(document)

    expect(firstObserver.disconnected).toBe(true)
  })

  it('initializes embedded sticky CTAs on a4.embed.ready', () => {
    const { bar } = buildPage({ sourceVisible: true })

    document.dispatchEvent(new Event('a4.embed.ready'))

    expect(createdObservers).toHaveLength(1)
    expect(bar.hidden).toBe(true)
  })

  it('initializes immediately when DOMContentLoaded has already fired', () => {
    const readyStateDescriptor = Object.getOwnPropertyDescriptor(document, 'readyState')
    Object.defineProperty(document, 'readyState', {
      configurable: true,
      value: 'complete'
    })

    try {
      const { bar } = buildPage({ sourceVisible: true })

      jest.isolateModules(function () {
        require('./sticky_cta')
      })

      expect(createdObservers).toHaveLength(1)
      expect(bar.hidden).toBe(true)
    } finally {
      if (readyStateDescriptor) {
        Object.defineProperty(document, 'readyState', readyStateDescriptor)
      } else {
        delete document.readyState
      }
    }
  })
})
