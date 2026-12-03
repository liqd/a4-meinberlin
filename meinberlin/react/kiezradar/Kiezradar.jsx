import React, { Suspense, useState } from 'react'
import django from 'django'
import { useNavigate } from 'react-router-dom'
import { updateItem } from '../contrib/helpers'
import { ToggleSwitch } from '../contrib/ToggleSwitch'
import { alert as Alert } from 'adhocracy4'

const KiezradarMap = React.lazy(() => import('./KiezradarMap'))

const loadingMapText = django.gettext('Loading map...')
const nameYourKiezText = django.gettext('Name your Kiez selection')
const saveText = django.gettext('Save Kiez selection')
const savingText = django.gettext('Saving')
const errorText = django.gettext('Error')
const errorUpdateKiezText = django.gettext('Failed to update kiezradar filter')
const isRequiredText = django.pgettext('Form validation', 'is required.')
const requiredFieldText = `"${nameYourKiezText}" ${isRequiredText}`
const notificationsToggleText = django.gettext(
  'Enable notifications for this Kiez'
)
const notificationsToggleHint = django.gettext(
  'You will be notified about new projects in this Kiez, just like for a saved search in the Kiezradar.'
)
const emailNotificationsHintText = django.gettext(
  'Your notification or e-mail settings currently prevent these notifications from being sent.'
)
const notificationSettingsLinkText = django.gettext(
  'Manage notification settings'
)

const CENTRAL_BERLIN = [13.4050, 52.5200]
const MIN_RADIUS = 500
const MAX_RADIUS = 3000

const defaultPoint = {
  type: 'Feature',
  geometry: {
    type: 'Point',
    coordinates: CENTRAL_BERLIN
  }
}

export default function Kiezradar ({
  kiezradar,
  apiUrl,
  kiezradarFiltersUrl,
  notificationSettingsUrl,
  notificationEmailHint,
  limitExceeded,
  onKiezradarSave,
  ...props
}) {
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [point, setPoint] = useState(kiezradar?.point ?? defaultPoint)
  const [radius, setRadius] = useState(kiezradar?.radius ?? MIN_RADIUS)
  const [notificationsEnabled, setNotificationsEnabled] = useState(
    kiezradar?.notifications_enabled ?? false
  )
  const showEmailHint = kiezradar?.notification_email_hint ?? notificationEmailHint
  const toggleId = 'kiez-notifications-' + (kiezradar?.id ?? 'new')
  const toggleHintId = toggleId + '-hint'

  const handleLocationChange = ({ point, radius }) => {
    setPoint(point)
    setRadius(radius)
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError(null)

    const nameInput = e.target.elements.name
    const nameValue = nameInput?.value?.trim()

    if (!nameValue) {
      setLoading(false)
      setError(requiredFieldText)
      nameInput.focus()
      return
    }

    try {
      const payload = {
        name: nameValue,
        point,
        radius,
        notifications: notificationsEnabled
      }
      const url = apiUrl + (kiezradar ? kiezradar.id + '/' : '')
      const method = kiezradar ? 'PATCH' : 'POST'

      const response = await updateItem(payload, url, method)
      const data = await response.json()

      if (!response.ok) {
        throw new Error(errorUpdateKiezText)
      }

      onKiezradarSave(data)
      navigate(kiezradarFiltersUrl)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const handleNameChange = (e) => {
    if (e.target.value.trim() && error === requiredFieldText) {
      setError(null)
    }
  }

  const markerPosition = [...point.geometry.coordinates].reverse()

  return (
    <>
      <Suspense fallback={<div>{loadingMapText}</div>}>
        <KiezradarMap
          {...props}
          center={kiezradar ? markerPosition : null}
          position={markerPosition}
          radius={radius}
          minRadius={MIN_RADIUS}
          maxRadius={MAX_RADIUS}
          onChange={handleLocationChange}
        />
      </Suspense>

      {error && (
        <div className="kiezradar__error">
          <Alert
            type="danger"
            message={error === requiredFieldText ? error : errorText + ': ' + error}
          />
        </div>
      )}

      <form className="form--base" onSubmit={handleSubmit} noValidate>
        <div className="form-group form-group form-group--inline fullspace align-bottom">
          <div className="form-group">
            <label htmlFor="name">{nameYourKiezText}*</label>
            <input
              id="name"
              name="name"
              type="text"
              defaultValue={kiezradar?.name}
              required
              autoComplete="organization"
              onChange={handleNameChange}
            />
          </div>
          <div className="kiezradar__form-button">
            <button
              className="button"
              type="submit"
              disabled={loading || (!kiezradar && limitExceeded)}
            >
              {loading ? savingText + '...' : saveText}
            </button>
          </div>
        </div>
        <div className="form-group kiezradar__notifications">
          <ToggleSwitch
            uniqueId={toggleId}
            className="kiezradar__notifications-toggle"
            checked={notificationsEnabled}
            toggleSwitch={() => setNotificationsEnabled(!notificationsEnabled)}
            labelLeft={false}
            switchStr={notificationsToggleText}
            ariaDescribedBy={toggleHintId}
          />
          <p id={toggleHintId} className="form-hint">
            {notificationsToggleHint}
          </p>
          {showEmailHint && (
            <p className="form-hint">
              {emailNotificationsHintText}{' '}
              <a href={notificationSettingsUrl}>{notificationSettingsLinkText}</a>
            </p>
          )}
        </div>
      </form>
    </>
  )
}
