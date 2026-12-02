document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('[data-event-calendar]').forEach(function (root) {
    const toggle = root.querySelector('.event-calendar')
    const menu = root.querySelector('.event-calendar-menu')
    if (!toggle || !menu) {
      return
    }

    function close () {
      root.classList.remove('is-open')
      toggle.setAttribute('aria-expanded', 'false')
      menu.hidden = true
    }

    function open () {
      root.classList.add('is-open')
      toggle.setAttribute('aria-expanded', 'true')
      menu.hidden = false
    }

    toggle.addEventListener('click', function (event) {
      event.preventDefault()
      if (menu.hidden) {
        open()
      } else {
        close()
      }
    })

    document.addEventListener('click', function (event) {
      if (!root.contains(event.target)) {
        close()
      }
    })

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !menu.hidden) {
        close()
        toggle.focus()
      }
    })
  })
})
