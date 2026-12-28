// Keep in sync with $breakpoint-down in styles_dashboard/_variables.scss (50rem).
const DESKTOP_PREVIEW_MIN_WIDTH_PX = 800

let afterSwapBound = false

export function getDefaultPreviewDevice () {
  return window.matchMedia(`(min-width: ${DESKTOP_PREVIEW_MIN_WIDTH_PX}px)`).matches
    ? 'desktop'
    : 'mobile'
}

export function setPreviewDevice (previewModal, device) {
  if (!previewModal) return

  previewModal.classList.remove(
    'preview-modal--desktop',
    'preview-modal--mobile'
  )
  previewModal.classList.add(`preview-modal--${device}`)

  const frame = previewModal.querySelector('.preview-modal__frame')
  if (frame) {
    frame.classList.remove(
      'preview-modal__frame--desktop',
      'preview-modal__frame--mobile'
    )
    frame.classList.add(`preview-modal__frame--${device}`)
  }

  const toggle = previewModal.querySelector('.preview-modal__toggle')
  if (!toggle) return

  toggle.querySelectorAll('[data-preview-device]').forEach((button) => {
    const isActive = button.dataset.previewDevice === device
    button.classList.toggle('is-active', isActive)
    button.setAttribute('aria-pressed', isActive ? 'true' : 'false')
  })
}

export function bindPreviewDeviceToggle (root) {
  if (!root || root.dataset.previewDeviceBound) return
  root.dataset.previewDeviceBound = 'true'

  root.addEventListener('click', (event) => {
    const toggleButton = event.target.closest('[data-preview-device]')
    if (!toggleButton) return

    const previewModal = toggleButton.closest('.preview-modal')
    if (!previewModal) return

    event.preventDefault()
    setPreviewDevice(previewModal, toggleButton.dataset.previewDevice)
  })

  if (afterSwapBound) return
  afterSwapBound = true

  document.body.addEventListener('htmx:afterSwap', (event) => {
    const target = event.detail.target
    if (!target || !target.classList.contains('modal-content')) return
    const previewModal = (
      target.closest('.preview-modal') ||
      target.querySelector('.preview-modal')
    )
    if (!previewModal) return
    setPreviewDevice(previewModal, getDefaultPreviewDevice())
  })
}
