import React, { useCallback, useEffect, useRef, useState } from 'react'
import django from 'django'
import { useCreateSearchProfile } from '../kiezradar/use-create-search-profile'
import { updateItem } from '../contrib/helpers'
import Modal from '../contrib/Modal'

const translated = {
  promptAuth: django.gettext('Want to hear about new projects and plans for this search?'),
  save: django.gettext('Save search'),
  promptAnon: django.gettext('With an account, you can save this search and hear about new projects and plans that match it.'),
  loginSave: django.gettext('Log in and save search'),
  saved: django.gettext('Your search has been saved. We’ll let you know about new projects and plans that match your search. You can change your <a href="%(notificationSettings)s">notification settings</a> or edit your <a href="%(savedSearches)s">saved searches</a> at any time.'),
  savedAfterLogin: django.gettext('You’re logged in and your search has been saved. We’ll let you know about new projects and plans that match your search. You can change your <a href="%(notificationSettings)s">notification settings</a> or edit your <a href="%(savedSearches)s">saved searches</a> at any time.'),
  emailReminder: django.gettext('Make sure email notifications are enabled.'),
  error: django.gettext('Something went wrong. The search could not be saved.'),
  retry: django.gettext('Try again'),
  close: django.gettext('Close notice'),
  saving: django.gettext('Saving'),
  modalTitle: django.gettext('Login or register to save a search profile'),
  modalMessage: django.gettext('To save your search profile and access it later, please log in or create an account.'),
  modalButton: django.gettext('Continue to login')
}

const SESSION_SHOWN_KEY = 'saveSearchBannerShownRunId'
export const PENDING_SAVE_KEY = 'saveSearchPendingIntent'
const PENDING_SAVE_TTL_MS = 30 * 60 * 1000

let inMemoryShownRunId = null

const readShownRunId = () => {
  try {
    const stored = window.sessionStorage.getItem(SESSION_SHOWN_KEY)
    if (stored !== null) {
      inMemoryShownRunId = stored
      return stored
    }
  } catch (e) {
    return inMemoryShownRunId
  }
  return null
}

const writeShownRunId = (runId) => {
  inMemoryShownRunId = runId
  try {
    window.sessionStorage.setItem(SESSION_SHOWN_KEY, runId)
  } catch (e) {}
}

export const getSearchIdentity = (appliedFilters) => {
  const sorted = (values) => [...(values || [])].sort()
  return JSON.stringify({
    search: appliedFilters?.search || '',
    districts: sorted(appliedFilters?.districts),
    organisation: sorted(appliedFilters?.organisation),
    participations: sorted(appliedFilters?.participations),
    topics: sorted(appliedFilters?.topics),
    projectState: sorted(appliedFilters?.projectState),
    plansOnly: Boolean(appliedFilters?.plansOnly),
    kiezradars: sorted(appliedFilters?.kiezradars)
  })
}

const readPendingSaveIntent = () => {
  try {
    const stored = window.sessionStorage.getItem(PENDING_SAVE_KEY)
    if (!stored) return null
    const intent = JSON.parse(stored)
    if (!intent || typeof intent.search !== 'string') return null
    return Date.now() - Number(intent.timestamp) < PENDING_SAVE_TTL_MS
      ? intent
      : null
  } catch (e) {
    return null
  }
}

const clearPendingSaveIntent = () => {
  try {
    window.sessionStorage.removeItem(PENDING_SAVE_KEY)
  } catch (e) {}
}

const hasSearchCriterion = (appliedFilters) => {
  if (!appliedFilters) return false
  return Boolean(
    (appliedFilters.search && appliedFilters.search.trim()) ||
    (appliedFilters.districts && appliedFilters.districts.length) ||
    (appliedFilters.kiezradars && appliedFilters.kiezradars.length) ||
    (appliedFilters.topics && appliedFilters.topics.length)
  )
}

const buildConfirmationMessage = (template, { notificationSettingsUrl, searchProfilesUrl }) => {
  return django.interpolate(
    template,
    {
      notificationSettings: notificationSettingsUrl,
      savedSearches: searchProfilesUrl
    },
    true
  )
}

export default function SaveSearchBanner ({
  isAuthenticated,
  isGuestUser,
  showSaveSearchBanner,
  searchProfile,
  searchProfilesCount,
  appliedFilters,
  districts,
  organisations,
  topicChoices,
  participationChoices,
  projectStatus,
  kiezradars,
  searchProfilesApiUrl,
  searchProfilesUrl,
  notificationSettingsUrl,
  saveSearchBannerMarkUrl,
  searchRunId,
  onSearchProfileCreate,
  onVisibilityChange
}) {
  const [pendingSaveIntent] = useState(readPendingSaveIntent)

  const isRegularUser = isAuthenticated && !isGuestUser
  const isGuest = Boolean(isGuestUser)
  const isEligible = isRegularUser &&
    Boolean(showSaveSearchBanner) &&
    !searchProfile &&
    searchProfilesCount === 0

  const [dismissed, setDismissed] = useState(false)
  const [sessionVisible, setSessionVisible] = useState(false)
  const [authPromptShown, setAuthPromptShown] = useState(false)
  const [authConsumed, setAuthConsumed] = useState(false)
  const [confirmationVariant, setConfirmationVariant] = useState(null)
  const [modalOpen, setModalOpen] = useState(false)
  const [markAttempted, setMarkAttempted] = useState(false)
  const sessionEvaluatedRef = useRef(null)
  const autoSaveAttemptedRef = useRef(false)

  const hasCriterion = hasSearchCriterion(appliedFilters)
  const pendingSave = Boolean(
    pendingSaveIntent &&
    Date.now() - Number(pendingSaveIntent.timestamp) < PENDING_SAVE_TTL_MS &&
    pendingSaveIntent.search === getSearchIdentity(appliedFilters)
  )

  const handleSearchProfileCreate = useCallback((profile, limitExceeded) => {
    clearPendingSaveIntent()
    if (limitExceeded) {
      return
    }
    setConfirmationVariant(pendingSave ? 'afterLogin' : 'saved')
    if (onSearchProfileCreate) {
      onSearchProfileCreate(profile)
    }
  }, [pendingSave, onSearchProfileCreate])

  const {
    loading,
    error,
    createSearchProfile
  } = useCreateSearchProfile({
    searchProfilesApiUrl,
    appliedFilters,
    districts,
    organisations,
    topicChoices,
    participationChoices,
    projectStatus,
    kiezradars,
    searchProfilesCount,
    onSearchProfileCreate: handleSearchProfileCreate
  })

  const markShown = useCallback(async () => {
    if (!saveSearchBannerMarkUrl) return false
    try {
      const response = await updateItem({}, saveSearchBannerMarkUrl, 'POST')
      if (!response.ok) return false
      const data = await response.json()
      return Boolean(data.claimed)
    } catch (e) {
      return false
    }
  }, [saveSearchBannerMarkUrl])

  useEffect(() => {
    if (!isRegularUser) return
    if (authPromptShown || authConsumed || dismissed) return
    if (!isEligible || !hasCriterion) return
    if (markAttempted) return

    setMarkAttempted(true)
    markShown().then((claimed) => {
      if (claimed) {
        setAuthPromptShown(true)
      }
    })
  }, [
    isRegularUser,
    authPromptShown,
    authConsumed,
    dismissed,
    isEligible,
    hasCriterion,
    markAttempted,
    markShown
  ])

  useEffect(() => {
    if (!isRegularUser) return
    if (authPromptShown && !hasCriterion) {
      setAuthConsumed(true)
    }
  }, [isRegularUser, authPromptShown, hasCriterion])

  useEffect(() => {
    if (isGuest) {
      sessionEvaluatedRef.current = null
      setSessionVisible(false)
      return
    }
    if (isRegularUser) return
    if (!hasCriterion) {
      sessionEvaluatedRef.current = null
      setSessionVisible(false)
      return
    }
    if (sessionEvaluatedRef.current === searchRunId) return

    sessionEvaluatedRef.current = searchRunId
    const storedRunId = readShownRunId()
    if (storedRunId !== String(searchRunId)) {
      writeShownRunId(String(searchRunId))
      setDismissed(false)
      setSessionVisible(true)
    } else {
      setSessionVisible(false)
    }
  }, [isGuest, isRegularUser, hasCriterion, searchRunId])

  useEffect(() => {
    if (!pendingSave) return
    if (!isRegularUser) return
    if (!hasCriterion) return
    if (confirmationVariant) return
    if (autoSaveAttemptedRef.current) return

    autoSaveAttemptedRef.current = true
    createSearchProfile()
  }, [pendingSave, isRegularUser, hasCriterion])

  const promptVisible = !dismissed && !confirmationVariant && !error && (
    isRegularUser
      ? authPromptShown && !authConsumed && hasCriterion
      : sessionVisible && hasCriterion
  )

  const confirmationVisible = Boolean(confirmationVariant) && !dismissed
  const errorVisible = Boolean(error) && !confirmationVariant && !dismissed
  const isVisible = !isGuest && (promptVisible || confirmationVisible || errorVisible)

  useEffect(() => {
    if (onVisibilityChange) {
      onVisibilityChange(isVisible)
    }
  }, [isVisible, onVisibilityChange])

  const dismiss = () => {
    setDismissed(true)
    setSessionVisible(false)
    setConfirmationVariant(null)
  }

  const openLogin = () => {
    setModalOpen(true)
  }

  const continueToLogin = () => {
    try {
      window.sessionStorage.setItem(
        PENDING_SAVE_KEY,
        JSON.stringify({
          timestamp: Date.now(),
          search: getSearchIdentity(appliedFilters)
        })
      )
    } catch (e) {}
    const nextUrl = window.location.pathname + window.location.search
    window.location = '/accounts/login/?next=' + encodeURIComponent(nextUrl)
  }

  if (!isVisible) {
    return null
  }

  let type = 'info'
  let icon = 'fa-solid fa-circle-info'
  let content = null
  let actions = null

  if (confirmationVisible) {
    type = 'success'
    icon = 'fa-solid fa-circle-check'
    const template = confirmationVariant === 'afterLogin'
      ? translated.savedAfterLogin
      : translated.saved
    content = (
      <>
        <p
          className="alert__text save-search-banner__text"
          dangerouslySetInnerHTML={{
            __html: buildConfirmationMessage(template, {
              notificationSettingsUrl,
              searchProfilesUrl
            })
          }}
        />
        <p className="alert__text save-search-banner__hint">{translated.emailReminder}</p>
      </>
    )
  } else if (errorVisible) {
    type = 'danger'
    icon = 'fa-solid fa-triangle-exclamation'
    content = <p className="alert__text save-search-banner__text">{translated.error}</p>
    actions = (
      <button
        type="button"
        className="button button--light save-search-banner__button"
        onClick={createSearchProfile}
        disabled={loading}
      >
        {translated.retry}
      </button>
    )
  } else if (isRegularUser) {
    content = <p className="alert__text save-search-banner__text">{translated.promptAuth}</p>
    actions = (
      <button
        type="button"
        className="button button--light save-search-banner__button"
        onClick={createSearchProfile}
        disabled={loading}
      >
        {loading ? translated.saving + '...' : translated.save}
      </button>
    )
  } else {
    content = <p className="alert__text save-search-banner__text">{translated.promptAnon}</p>
    actions = (
      <button
        type="button"
        className="button button--light save-search-banner__button"
        onClick={openLogin}
      >
        {translated.loginSave}
      </button>
    )
  }

  return (
    <>
      <div className="container">
        <div
          className={'alert alert--' + type + ' save-search-banner'}
          role={errorVisible ? 'alert' : 'status'}
          aria-live={errorVisible ? 'assertive' : 'polite'}
          aria-atomic="true"
        >
          <div className="alert__content save-search-banner__content">
            <i className={icon + ' save-search-banner__icon'} aria-hidden="true" />
            <div className="save-search-banner__body">{content}</div>
            {actions && <div className="save-search-banner__actions">{actions}</div>}
          </div>
          <button
            type="button"
            className="alert__close save-search-banner__close"
            aria-label={translated.close}
            onClick={dismiss}
          >
            <span className="fa fa-times" aria-hidden="true" />
          </button>
        </div>
      </div>
      {modalOpen && (
        <Modal
          title={translated.modalTitle}
          message={translated.modalMessage}
          buttonText={translated.modalButton}
          onConfirm={continueToLogin}
          onClose={() => setModalOpen(false)}
        />
      )}
    </>
  )
}
