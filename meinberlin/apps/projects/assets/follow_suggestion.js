import Cookies from 'js-cookie'

import { ACTION_EVENT } from '../../../assets/js/action-events'

const actionPatterns = [
  { url: /\/comments\//, methods: ['POST'], type: 'comment' },
  { url: /\/ratings\//, methods: ['POST', 'PATCH'], type: 'rating' },
  { url: /\/tokenvotes(\/|$)/, methods: ['POST', 'DELETE'], type: 'vote' },
  { url: /\/likes\//, methods: ['POST'], type: 'like' },
  { url: /\/polls\/[^/]+\/vote\//, methods: ['POST'], type: 'vote' }
]

function getActionType (url, method) {
  if (!url || !method) return null
  const requestMethod = method.toUpperCase()
  const pattern = actionPatterns.find(
    (candidate) =>
      candidate.methods.includes(requestMethod) && candidate.url.test(url)
  )
  return pattern ? pattern.type : null
}

function getBanner () {
  return document.querySelector('[data-follow-suggestion]')
}

function showState (banner, state) {
  banner.hidden = false
  banner.querySelectorAll('[data-follow-suggestion-state]').forEach((element) => {
    element.hidden = element.dataset.followSuggestionState !== state
  })
}

function setHeadline (banner, type) {
  if (!type) return
  const headline = banner.querySelector('[data-follow-suggestion-headline]')
  if (!headline) return
  const key = `headline${type.charAt(0).toUpperCase()}${type.slice(1)}`
  const text = headline.dataset[key]
  if (!text) return
  headline.textContent = text
  headline.hidden = false
}

function claim (banner, type) {
  if (!banner || banner.dataset.claiming === 'true' || banner.dataset.shown === 'true') {
    return
  }

  banner.dataset.claiming = 'true'
  $.ajax({
    url: banner.dataset.claimUrl,
    method: 'POST',
    dataType: 'json',
    headers: { 'X-CSRFToken': Cookies.get('csrftoken') }
  })
    .done((data) => {
      banner.dataset.shown = 'true'
      if (data && data.show) {
        setHeadline(banner, type)
        showState(banner, 'initial')
      }
    })
    .always(() => {
      delete banner.dataset.claiming
    })
}

function followProject (banner) {
  const buttons = banner.querySelectorAll(
    '[data-follow-suggestion-follow], [data-follow-suggestion-retry]'
  )
  buttons.forEach((button) => {
    button.disabled = true
  })

  $.ajax({
    url: banner.dataset.followUrl,
    method: 'PUT',
    contentType: 'application/json; charset=utf-8',
    data: JSON.stringify({ enabled: true }),
    dataType: 'json',
    headers: { 'X-CSRFToken': Cookies.get('csrftoken') }
  })
    .done(() => {
      showState(banner, 'confirmation')
      banner.dataset.shown = 'true'
    })
    .fail(() => {
      showState(banner, 'error')
    })
    .always(() => {
      buttons.forEach((button) => {
        button.disabled = false
      })
    })
}

function setupBanner (banner) {
  banner.addEventListener('click', (event) => {
    const closeButton = event.target.closest('[data-follow-suggestion-close]')
    if (closeButton) {
      event.preventDefault()
      banner.hidden = true
      banner.dataset.dismissed = 'true'
      return
    }

    const followButton = event.target.closest(
      '[data-follow-suggestion-follow], [data-follow-suggestion-retry]'
    )
    if (followButton) {
      event.preventDefault()
      followProject(banner)
    }
  })

  if (banner.dataset.initialTrigger === 'true') {
    setHeadline(banner, banner.dataset.initialType)
    claim(banner)
  } else if (!banner.hidden) {
    // Server-rendered confirmation after login/registration.
    banner.dataset.shown = 'true'
  }
}

function init () {
  const banner = getBanner()
  if (!banner) return

  setupBanner(banner)

  $(document).on('ajaxSuccess', function (event, xhr, settings) {
    const type = getActionType(settings.url, settings.type)
    if (type) {
      claim(banner, type)
    }
  })

  document.addEventListener(ACTION_EVENT, function (event) {
    const { url, method } = event.detail || {}
    const type = getActionType(url, method)
    if (type) {
      claim(banner, type)
    }
  })
}

document.addEventListener('DOMContentLoaded', init, false)
