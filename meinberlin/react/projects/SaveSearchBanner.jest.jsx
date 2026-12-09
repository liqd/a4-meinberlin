import React from 'react'
import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import SaveSearchBanner, { PENDING_SAVE_KEY, getSearchIdentity } from './SaveSearchBanner'
import { updateItem } from '../contrib/helpers'

jest.mock('../contrib/helpers', () => ({
  updateItem: jest.fn()
}))

const SESSION_SHOWN_KEY = 'saveSearchBannerShownRunId'

const defaultProps = {
  isAuthenticated: false,
  isGuestUser: false,
  showSaveSearchBanner: false,
  searchProfile: null,
  searchProfilesCount: 0,
  appliedFilters: {
    search: 'abc',
    districts: [],
    organisation: [],
    participations: [],
    topics: [],
    projectState: ['active', 'future'],
    plansOnly: false,
    kiezradars: []
  },
  districts: [],
  organisations: [],
  topicChoices: [],
  participationChoices: [],
  projectStatus: [],
  kiezradars: [],
  searchProfilesApiUrl: '/api/searchprofiles/',
  searchProfilesUrl: '/account/search-profiles/',
  notificationSettingsUrl: '/account/notification-settings/',
  saveSearchBannerMarkUrl: '/api/save-search-banner/mark-shown/',
  searchRunId: 'run-1',
  onSearchProfileCreate: jest.fn(),
  onVisibilityChange: jest.fn()
}

const renderBanner = (props = {}, { initialEntries = ['/'] } = {}) => {
  return render(
    <MemoryRouter initialEntries={initialEntries}>
      <SaveSearchBanner {...defaultProps} {...props} />
    </MemoryRouter>
  )
}

const mockSuccessfulSave = ({ claimed = true } = {}) => {
  const profile = { id: 1, name: 'Searchprofile 1' }
  updateItem.mockImplementation((data, url) => {
    if (url === defaultProps.saveSearchBannerMarkUrl) {
      return Promise.resolve({
        ok: true,
        json: jest.fn().mockResolvedValue({ claimed })
      })
    }
    return Promise.resolve({
      ok: true,
      json: jest.fn().mockResolvedValue(profile)
    })
  })
  return profile
}

const setPendingSaveIntent = (appliedFilters = defaultProps.appliedFilters, timestamp = Date.now()) => {
  window.sessionStorage.setItem(
    PENDING_SAVE_KEY,
    JSON.stringify({
      timestamp,
      search: getSearchIdentity(appliedFilters)
    })
  )
}

describe('SaveSearchBanner', () => {
  beforeEach(() => {
    jest.clearAllMocks()
    window.sessionStorage.clear()
  })

  afterEach(() => {
    jest.restoreAllMocks()
  })

  it('does not render without a search criterion', () => {
    renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: true,
      appliedFilters: { ...defaultProps.appliedFilters, search: '' }
    })

    expect(screen.queryByRole('status')).not.toBeInTheDocument()
  })

  it('shows the logged-out prompt and hides it on close', () => {
    renderBanner()

    expect(screen.getByText(/With an account, you can save this search/)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Log in and save search' })).toBeInTheDocument()

    fireEvent.click(screen.getByRole('button', { name: 'Close notice' }))

    expect(screen.queryByRole('status')).not.toBeInTheDocument()
  })

  it('does not show again on reload for the same search run', () => {
    window.sessionStorage.setItem(SESSION_SHOWN_KEY, 'run-1')
    const { rerender } = renderBanner()

    expect(screen.queryByRole('status')).not.toBeInTheDocument()

    rerender(
      <MemoryRouter initialEntries={['/']}>
        <SaveSearchBanner {...defaultProps} searchRunId="run-2" />
      </MemoryRouter>
    )

    expect(screen.getByText(/With an account, you can save this search/)).toBeInTheDocument()
  })

  it('falls back to in-memory shown state when sessionStorage is unavailable', () => {
    jest.spyOn(Storage.prototype, 'getItem').mockImplementation(() => {
      throw new Error('blocked')
    })
    jest.spyOn(Storage.prototype, 'setItem').mockImplementation(() => {
      throw new Error('blocked')
    })

    const { rerender } = renderBanner({ searchRunId: 'storage-run' })

    expect(screen.getByText(/With an account, you can save this search/)).toBeInTheDocument()

    rerender(
      <MemoryRouter initialEntries={['/']}>
        <SaveSearchBanner
          {...defaultProps}
          appliedFilters={{ ...defaultProps.appliedFilters, search: '' }}
          searchRunId="storage-run"
        />
      </MemoryRouter>
    )
    expect(screen.queryByRole('status')).not.toBeInTheDocument()

    rerender(
      <MemoryRouter initialEntries={['/']}>
        <SaveSearchBanner {...defaultProps} searchRunId="storage-run" />
      </MemoryRouter>
    )
    expect(screen.queryByRole('status')).not.toBeInTheDocument()
  })

  it('saves the search and shows a confirmation for logged-in users', async () => {
    const profile = mockSuccessfulSave()
    const onSearchProfileCreate = jest.fn()

    renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: true,
      onSearchProfileCreate
    })

    fireEvent.click(await screen.findByRole('button', { name: 'Save search' }))

    await waitFor(() => {
      expect(onSearchProfileCreate).toHaveBeenCalledWith(profile)
    })
    expect(screen.getByText(/Your search has been saved/)).toBeInTheDocument()
    expect(screen.getByText(/Make sure email notifications are enabled/)).toBeInTheDocument()
    expect(updateItem).toHaveBeenCalledWith(
      expect.anything(),
      defaultProps.saveSearchBannerMarkUrl,
      'POST'
    )
  })

  it('shows an error and allows retrying', async () => {
    updateItem.mockImplementation((data, url) => {
      if (url === defaultProps.saveSearchBannerMarkUrl) {
        return Promise.resolve({
          ok: true,
          json: jest.fn().mockResolvedValue({ claimed: true })
        })
      }
      return Promise.reject(new Error('failed'))
    })

    renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: true
    })

    fireEvent.click(await screen.findByRole('button', { name: 'Save search' }))

    expect(await screen.findByText(/Something went wrong. The search could not be saved./)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Try again' })).toBeInTheDocument()
  })

  it('does not show the logged-in prompt when the display window is already claimed', async () => {
    mockSuccessfulSave({ claimed: false })

    renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: true
    })

    await waitFor(() => {
      expect(updateItem).toHaveBeenCalledWith(
        expect.anything(),
        defaultProps.saveSearchBannerMarkUrl,
        'POST'
      )
    })
    await waitFor(() => {
      expect(screen.queryByText(/Want to hear about new projects and plans for this search/)).not.toBeInTheDocument()
    })
  })

  it('automatically saves a pending search after login', async () => {
    const profile = mockSuccessfulSave()
    const onSearchProfileCreate = jest.fn()
    setPendingSaveIntent()

    renderBanner(
      {
        isAuthenticated: true,
        showSaveSearchBanner: false,
        onSearchProfileCreate
      },
      { initialEntries: ['/?search=abc'] }
    )

    await waitFor(() => {
      expect(onSearchProfileCreate).toHaveBeenCalledWith(profile)
    })
    expect(screen.getByText(/You’re logged in and your search has been saved/)).toBeInTheDocument()
    expect(window.sessionStorage.getItem(PENDING_SAVE_KEY)).toBeNull()
  })

  it('only auto-saves a pending search when the login return matches that search', async () => {
    const profile = mockSuccessfulSave()
    const onSearchProfileCreate = jest.fn()
    const searchA = { ...defaultProps.appliedFilters, search: 'abc' }
    const searchB = { ...defaultProps.appliedFilters, search: 'def' }
    setPendingSaveIntent(searchA)

    const { rerender } = renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: false,
      appliedFilters: searchB,
      onSearchProfileCreate
    })

    await waitFor(() => {
      expect(updateItem).not.toHaveBeenCalled()
    })
    expect(onSearchProfileCreate).not.toHaveBeenCalled()
    expect(window.sessionStorage.getItem(PENDING_SAVE_KEY)).not.toBeNull()

    rerender(
      <MemoryRouter initialEntries={['/']}>
        <SaveSearchBanner
          {...defaultProps}
          isAuthenticated
          showSaveSearchBanner={false}
          appliedFilters={searchA}
          onSearchProfileCreate={onSearchProfileCreate}
        />
      </MemoryRouter>
    )

    await waitFor(() => {
      expect(onSearchProfileCreate).toHaveBeenCalledWith(profile)
    })
    expect(window.sessionStorage.getItem(PENDING_SAVE_KEY)).toBeNull()
  })

  it('does not auto-save when the pending intent expires after mount', async () => {
    mockSuccessfulSave()
    const onSearchProfileCreate = jest.fn()
    const now = Date.now()
    const dateSpy = jest.spyOn(Date, 'now').mockReturnValue(now)
    const searchA = { ...defaultProps.appliedFilters, search: 'abc' }
    const searchB = { ...defaultProps.appliedFilters, search: 'def' }
    setPendingSaveIntent(searchA, now)

    const { rerender } = renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: false,
      appliedFilters: searchB,
      onSearchProfileCreate
    })

    await waitFor(() => {
      expect(updateItem).not.toHaveBeenCalled()
    })

    dateSpy.mockReturnValue(now + 31 * 60 * 1000)

    rerender(
      <MemoryRouter initialEntries={['/']}>
        <SaveSearchBanner
          {...defaultProps}
          isAuthenticated
          showSaveSearchBanner={false}
          appliedFilters={searchA}
          onSearchProfileCreate={onSearchProfileCreate}
        />
      </MemoryRouter>
    )

    await waitFor(() => {
      expect(updateItem).not.toHaveBeenCalled()
    })
    expect(onSearchProfileCreate).not.toHaveBeenCalled()
    expect(window.sessionStorage.getItem(PENDING_SAVE_KEY)).not.toBeNull()
  })

  it('does not auto-save from a save-search url without an intent', async () => {
    mockSuccessfulSave()
    const onSearchProfileCreate = jest.fn()

    renderBanner(
      {
        isAuthenticated: true,
        showSaveSearchBanner: true,
        onSearchProfileCreate
      },
      { initialEntries: ['/?save-search=1&search=abc'] }
    )

    await waitFor(() => {
      expect(screen.queryByText(/You’re logged in and your search has been saved/)).not.toBeInTheDocument()
    })
    expect(onSearchProfileCreate).not.toHaveBeenCalled()
  })

  it('does not auto-save when the pending intent has expired', async () => {
    mockSuccessfulSave()
    const onSearchProfileCreate = jest.fn()
    setPendingSaveIntent(defaultProps.appliedFilters, Date.now() - 31 * 60 * 1000)

    renderBanner(
      {
        isAuthenticated: true,
        showSaveSearchBanner: false,
        onSearchProfileCreate
      },
      { initialEntries: ['/?search=abc'] }
    )

    await waitFor(() => {
      expect(screen.queryByText(/You’re logged in and your search has been saved/)).not.toBeInTheDocument()
    })
    expect(onSearchProfileCreate).not.toHaveBeenCalled()
  })

  it('does not show for guest users', () => {
    renderBanner({
      isAuthenticated: true,
      isGuestUser: true,
      showSaveSearchBanner: true
    })

    expect(screen.queryByRole('status')).not.toBeInTheDocument()
  })

  it('shows the banner when a topic is selected', () => {
    renderBanner({
      appliedFilters: {
        ...defaultProps.appliedFilters,
        search: '',
        topics: ['ANT']
      }
    })

    expect(screen.getByText(/With an account, you can save this search/)).toBeInTheDocument()
  })

  it('does not show for users with a saved search profile', () => {
    renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: true,
      searchProfilesCount: 1
    })

    expect(screen.queryByRole('status')).not.toBeInTheDocument()
  })

  it('does not show when the user is not eligible yet', () => {
    renderBanner({
      isAuthenticated: true,
      showSaveSearchBanner: false
    })

    expect(screen.queryByRole('status')).not.toBeInTheDocument()
  })
})
