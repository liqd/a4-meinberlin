function activateCaptcha (container) {
  if (!container.querySelector('.captcheck_container')) return

  const scripts = container.querySelectorAll('script[src]')
  if (scripts.length === 0) {
    document.dispatchEvent(new Event('a4.embed.ready'))
    return
  }

  scripts.forEach(function (script) {
    script.addEventListener('load', function () {
      document.dispatchEvent(new Event('a4.embed.ready'))
    })
  })
}

// htmx swaps can inject captcha widgets, also outside the auth modal (e.g. the
// plain signup wizard). Let embeds know so they initialise the new markup.
document.addEventListener('DOMContentLoaded', function () {
  document.body.addEventListener('htmx:afterSwap', function (event) {
    activateCaptcha(event.detail.target)
  })
})

function init () {
  const dialog = document.getElementById('auth-modal')
  if (!dialog) return

  const body = document.getElementById('auth-modal-body')
  if (!body) return

  // htmx loads the auth fragment into the body; open the dialog once it arrived.
  document.body.addEventListener('htmx:afterSwap', function (event) {
    if (event.detail.target !== body) return
    if (!dialog.open) dialog.showModal()
  })

  dialog.addEventListener('click', function (event) {
    if (event.target.closest('.js-auth-modal-close') || event.target === dialog) {
      dialog.close()
    }
  })

  dialog.addEventListener('close', function () {
    body.innerHTML = ''
  })
  dialog.addEventListener('cancel', function () {
    body.innerHTML = ''
  })
}

document.addEventListener('DOMContentLoaded', init, false)
