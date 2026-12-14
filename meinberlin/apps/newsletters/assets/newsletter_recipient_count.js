/* this code shows how many followers a selected project has, i.e. how many
   people will receive the newsletter */

const PROJECT_RECEIVERS = '2'
const COUNT_ELEMENT_ID = 'newsletter-recipient-count'
const PROJECT_SELECT_ID = 'id_project'
const REFRESH_INTERVAL_MS = 30000

function init () {
  const countElement = document.getElementById(COUNT_ELEMENT_ID)
  if (!countElement) return

  const projectSelect = document.getElementById(PROJECT_SELECT_ID)
  const form = projectSelect ? projectSelect.closest('form') : null
  const countUrl = countElement.dataset.recipientCountUrl
  if (!projectSelect || !form || !countUrl) return

  let requestToken = 0
  let refreshTimer = null

  function selectedReceivers () {
    const checked = form.querySelector('input[name="receivers"]:checked')
    if (checked) return String(checked.value)

    const hidden = form.querySelector(
      'input[type="hidden"][name="receivers"]'
    )
    return hidden ? String(hidden.value) : ''
  }

  function csrfToken () {
    const input = form.querySelector('input[name="csrfmiddlewaretoken"]')
    return input ? input.value : ''
  }

  function stopRefresh () {
    if (refreshTimer !== null) {
      window.clearInterval(refreshTimer)
      refreshTimer = null
    }
  }

  function clear () {
    requestToken++
    stopRefresh()
    countElement.textContent = ''
    countElement.removeAttribute('aria-busy')
  }

  function startRefresh () {
    stopRefresh()
    refreshTimer = window.setInterval(() => {
      if (document.visibilityState === 'visible') update()
    }, REFRESH_INTERVAL_MS)
  }

  function update () {
    const receivers = selectedReceivers()
    const project = projectSelect.value

    if (receivers !== PROJECT_RECEIVERS || !project) {
      clear()
      return
    }

    const token = ++requestToken
    countElement.setAttribute('aria-busy', 'true')

    const body = 'receivers=' + encodeURIComponent(receivers) +
      '&project=' + encodeURIComponent(project)

    fetch(countUrl, {
      method: 'POST',
      credentials: 'same-origin',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
        'X-CSRFToken': csrfToken()
      },
      body
    })
      .then((response) => {
        if (!response.ok) throw new Error('Could not load recipient count')
        return response.json()
      })
      .then((data) => {
        if (token !== requestToken) return
        if (data.visible && data.text) {
          if (countElement.textContent !== data.text) {
            countElement.textContent = data.text
          }
          startRefresh()
        } else {
          clear()
        }
        countElement.removeAttribute('aria-busy')
      })
      .catch(() => {
        if (token !== requestToken) return
        countElement.textContent = ''
        stopRefresh()
        countElement.removeAttribute('aria-busy')
      })
  }

  projectSelect.addEventListener('change', update)
  form.querySelectorAll('input[name="receivers"]').forEach((input) => {
    input.addEventListener('change', update)
  })

  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible' && countElement.textContent) {
      update()
    }
  })

  update()
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init, false)
} else {
  init()
}
