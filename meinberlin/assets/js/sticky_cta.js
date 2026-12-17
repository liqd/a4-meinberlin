let activeObserver = null

function isInViewport (element) {
  const rect = element.getBoundingClientRect()
  return (
    rect.bottom > 0 &&
    rect.right > 0 &&
    rect.top < window.innerHeight &&
    rect.left < window.innerWidth
  )
}

export function init (root) {
  if (activeObserver) {
    activeObserver.disconnect()
    activeObserver = null
  }

  const scope = root || document
  if (!scope || !scope.querySelectorAll) return null

  const bars = Array.from(scope.querySelectorAll('[data-sticky-cta]'))
  if (!bars.length) return null

  const sources = Array.from(scope.querySelectorAll('[data-sticky-cta-source]'))
  if (
    !sources.length ||
    typeof window === 'undefined' ||
    typeof window.IntersectionObserver !== 'function'
  ) {
    bars.forEach(function (bar) {
      bar.hidden = false
    })
    return null
  }

  const visibility = new Map()

  function update () {
    let anyVisible = false
    sources.forEach(function (source) {
      if (visibility.get(source)) anyVisible = true
    })
    bars.forEach(function (bar) {
      bar.hidden = anyVisible
    })
  }

  sources.forEach(function (source) {
    visibility.set(source, isInViewport(source))
  })
  update()

  const observer = new window.IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      visibility.set(entry.target, entry.isIntersecting)
    })
    update()
  }, { threshold: 0 })

  sources.forEach(function (source) {
    observer.observe(source)
  })
  activeObserver = observer

  return observer
}

if (typeof document !== 'undefined') {
  function initialize () {
    init(document)
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initialize, false)
  } else {
    initialize()
  }

  document.addEventListener('a4.embed.ready', initialize, false)
}
