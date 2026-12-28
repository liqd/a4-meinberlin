/* global django */
import { bindPreviewDeviceToggle } from '../../../assets/js/preview_modal'

const MODAL_ID = 'newsletter-preview-modal'
const PREVIEW_TRIGGER = '.js-newsletter-preview-trigger'
const TEST_TRIGGER = '.js-newsletter-test-send'
const SEND_TRIGGER = '.js-newsletter-send'
const STATUS_SELECTOR = '.js-newsletter-test-status'
const STATUS_DISMISS_MS = 8000
const STATUS_FADE_MS = 300

function clearStatusTimers (status) {
  window.clearTimeout(status._newsletterStatusTimer)
  window.clearTimeout(status._newsletterFadeTimer)
  status._newsletterStatusTimer = null
  status._newsletterFadeTimer = null
  status.classList.remove('is-fading')
}

function fadeOutStatus (status) {
  status.classList.add('is-fading')
  status._newsletterFadeTimer = window.setTimeout(() => {
    status.innerHTML = ''
    status.classList.remove('is-fading')
    status._newsletterFadeTimer = null
  }, STATUS_FADE_MS)
}

function clearTestStatus () {
  document.querySelectorAll(STATUS_SELECTOR).forEach((status) => {
    clearStatusTimers(status)
    if (!status.innerHTML.trim()) return

    fadeOutStatus(status)
  })
}

function scheduleStatusDismiss (status) {
  // Clear any pending dismiss/fade before deciding whether to schedule a new
  // one, so a stale success timer cannot wipe a newer error message.
  clearStatusTimers(status)

  const alert = status.querySelector('[data-autodismiss]')
  if (!alert) return

  status._newsletterStatusTimer = window.setTimeout(() => {
    fadeOutStatus(status)
  }, STATUS_DISMISS_MS)
}

function bindEditorChangeHandlers () {
  if (!window.editors) return

  Object.values(window.editors).forEach((editor) => {
    if (!editor || editor.__newsletterStatusBound) return
    editor.__newsletterStatusBound = true

    if (editor.model && editor.model.document) {
      editor.model.document.on('change:data', clearTestStatus)
    }
  })
}

function syncEditors () {
  bindEditorChangeHandlers()
  if (!window.editors) return

  Object.values(window.editors).forEach((editor) => {
    if (editor && typeof editor.updateSourceElement === 'function') {
      editor.updateSourceElement()
    }
  })
}

function confirmSend () {
  const projectSelect = document.getElementById('id_project')
  const selectedOption = projectSelect && projectSelect.selectedOptions[0]
  const projectName = selectedOption ? selectedOption.textContent.trim() : ''
  const checkedReceiver = document.querySelector(
    '#receiver-selection input[type="radio"]:checked'
  )
  const isProjectReceiver = !checkedReceiver || checkedReceiver.value === '2'
  const message = [
    django.gettext('Send this newsletter to the selected recipients?')
  ]

  if (isProjectReceiver && projectName) {
    message.push('', `"${projectName}"`)
  }

  message.push('', django.gettext('This cannot be undone.'))

  return window.confirm(message.join('\n'))
}

function init () {
  const modal = document.getElementById(MODAL_ID)
  if (!modal) return

  const modalContent = modal.querySelector('.modal-content')
  const loadingHtml = modalContent ? modalContent.innerHTML : ''
  const form = document.getElementById('newsletter-form')
  let lastTrigger = null

  bindPreviewDeviceToggle(modal)

  if (form) {
    form.addEventListener('input', clearTestStatus)
    form.addEventListener('change', clearTestStatus)
  }

  document.addEventListener('click', (event) => {
    const trigger = event.target.closest(PREVIEW_TRIGGER)
    if (trigger) {
      lastTrigger = trigger
      syncEditors()
      return
    }

    if (event.target.closest(TEST_TRIGGER)) {
      syncEditors()
    }
  }, true)

  document.addEventListener('click', (event) => {
    const sendButton = event.target.closest(SEND_TRIGGER)
    if (!sendButton) return

    syncEditors()
    if (confirmSend()) return

    event.preventDefault()
    event.stopImmediatePropagation()
  }, true)

  document.body.addEventListener('htmx:afterSwap', (event) => {
    if (!event.detail.target.matches(STATUS_SELECTOR)) return

    scheduleStatusDismiss(event.detail.target)

    const previewBody = event.detail.target.closest('.preview-modal__body')
    if (previewBody) {
      window.requestAnimationFrame(() => {
        previewBody.scrollTo({
          top: previewBody.scrollHeight,
          behavior: 'smooth'
        })
      })
    }
  })

  const showPreviewError = () => {
    if (!modalContent) return

    modalContent.innerHTML = (
      '<div class="modal-body">' +
        '<div class="alert alert--danger" role="alert">' +
          django.gettext('The preview could not be loaded. Please try again.') +
        '</div>' +
      '</div>'
    )
  }

  const showTestError = (target) => {
    clearStatusTimers(target)
    target.innerHTML = (
      '<div class="alert alert--danger" role="alert">' +
        django.gettext('The test email could not be sent. Please try again.') +
      '</div>'
    )
  }

  const handleError = (event) => {
    const target = event.detail.target
    if (target === modalContent) {
      showPreviewError()
    } else if (target && target.matches(STATUS_SELECTOR)) {
      showTestError(target)
    }
  }

  document.body.addEventListener('htmx:responseError', handleError)
  document.body.addEventListener('htmx:sendError', handleError)

  modal.addEventListener('hidden.bs.modal', () => {
    if (modalContent) modalContent.innerHTML = loadingHtml

    if (lastTrigger && document.contains(lastTrigger)) {
      lastTrigger.focus()
    }
    lastTrigger = null
  })
}

document.addEventListener('DOMContentLoaded', init, false)
