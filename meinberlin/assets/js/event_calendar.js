document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('[data-event-calendar]').forEach(function (root) {
    const toggle = root.querySelector('.event-calendar')
    const menu = root.querySelector('.event-calendar-menu')
    if (!toggle || !menu) {
      return
    }

    function close () {
      toggle.setAttribute('aria-expanded', 'false')
      menu.hidden = true
    }

    function open () {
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

    menu.addEventListener('click', function (event) {
      if (event.target.closest('.event-calendar-menu__item')) {
        close()
      }
    })

    root.addEventListener('focusout', function (event) {
      if (event.relatedTarget && !root.contains(event.relatedTarget)) {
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
