/* global django */
import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import ProjectsList from '../projects/ProjectsList'
import { ToggleSwitch } from '../contrib/ToggleSwitch'
import { IconSwitch } from '../contrib/IconSwitch'
import { alert as Alert, classNames } from 'adhocracy4'
import sortProjects from './sort-projects'
import ProjectsMap from './ProjectsMap'
import Spinner from '../contrib/Spinner'
import { ProjectsControlBar } from './ProjectsControlBar'
import SaveSearchBanner from './SaveSearchBanner'
import { filterProjects } from './filter-projects'
import { getDefaultProjectState, getDefaultState } from './getDefaultState'
import { useSearchParams } from 'react-router-dom'
import { toSearchParams } from '../contrib/helpers'

const pageHeader = django.gettext('Kiezradar')
const showMapStr = django.gettext('Show map')
const nothingStr = django.gettext('Unfortunately, there are no projects matching your search. Please adjust the search criteria.')
const showMapAriaStr = django.gettext('show map')
const listStr = django.gettext('List')
const mapStr = django.gettext('Map')
const visibleProjectsListHeaderStr = django.gettext('In this area')
const cityWideProjectsListHeaderStr = django.gettext('Citywide & district-wide')
const showListStr = django.gettext('show list')
const viewModeStr = django.gettext('View mode')
const noVisibleResultsStr = django.gettext('There are no suitable projects in this area. Try moving the map or adjusting your filters.')
const getResultCountText = (count) => {
  const foundProposalsText = django.ngettext(
    '1 Proposal found.',
    '%s Proposals found.',
    count
  )
  return django.interpolate(foundProposalsText, [count])
}

const SAVE_SEARCH_BANNER_RUN_KEY = 'saveSearchBannerRunId'

let inMemorySearchRunId = null

const createSearchRunId = () =>
  String(Date.now()) + '-' + Math.random().toString(36).slice(2)

const getInitialSearchRunId = () => {
  try {
    const stored = window.sessionStorage.getItem(SAVE_SEARCH_BANNER_RUN_KEY)
    if (stored) {
      inMemorySearchRunId = stored
      return stored
    }
  } catch (e) {}

  if (inMemorySearchRunId) {
    return inMemorySearchRunId
  }

  const newRunId = createSearchRunId()
  inMemorySearchRunId = newRunId
  try {
    window.sessionStorage.setItem(SAVE_SEARCH_BANNER_RUN_KEY, newRunId)
  } catch (e) {}
  return newRunId
}

const ProjectsListMapBox = ({
  topicChoices,
  projectApiUrl,
  plansApiUrl,
  extprojectApiUrl,
  privateprojectApiUrl,
  searchProfilesApiUrl,
  searchProfilesUrl,
  attribution,
  bounds,
  baseUrl,
  mapboxToken,
  omtToken,
  useVectorMap,
  // for filtering:
  districts,
  districtPolygons,
  polygon,
  participationChoices,
  projectStatus,
  organisations,
  kiezradars,
  searchProfile: initialSearchProfile,
  searchProfilesCount: initialSearchProfilesCount,
  showSaveSearchBanner,
  saveSearchBannerMarkUrl,
  notificationSettingsUrl,
  isAuthenticated,
  isGuestUser
}) => {
  const [searchParams, setSearchParams] = useSearchParams()
  const [searchProfile, setSearchProfile] = useState(initialSearchProfile)
  const [searchProfilesCount, setSearchProfilesCount] = useState(initialSearchProfilesCount)
  const [bannerVisible, setBannerVisible] = useState(false)
  const [searchRunId, setSearchRunId] = useState(getInitialSearchRunId)
  const [showMap, setShowMap] = useState(true)
  const [loading, setLoading] = useState(true)
  const [projectState, setProjectState] = useState(getDefaultProjectState(searchParams))
  const [items, setItems] = useState([])
  const [visibleProjects, setVisibleProjects] = useState([])
  const fetchCache = useRef({})
  const resultRef = useRef({})
  const mapRef = useRef(null)
  const [appliedFilters, setAppliedFilters] = useState(getDefaultState(searchParams, { districts, organisations, participationChoices, topicChoices, kiezradars }))
  const [alert, setAlert] = useState(null)
  const [error, setError] = useState(null)

  const setParams = (params) => {
    const searchParams = toSearchParams(params)
    setSearchParams(searchParams, { replace: true })
  }

  const onSearch = () => {
    const newRunId = createSearchRunId()
    inMemorySearchRunId = newRunId
    try {
      window.sessionStorage.setItem(SAVE_SEARCH_BANNER_RUN_KEY, newRunId)
    } catch (e) {}
    setSearchRunId(newRunId)
  }

  const handleSearchProfileCreate = (searchProfile, limitExceeded) => {
    if (limitExceeded) {
      return
    }
    setSearchProfile(searchProfile)
    setSearchProfilesCount(count => count + 1)
  }

  const [syncTrigger, setSyncTrigger] = useState(0)

  const fetchItems = useCallback(async () => {
    setLoading(true)
    const urls = [
      plansApiUrl,
      extprojectApiUrl,
      privateprojectApiUrl,
      ...projectState.map(state => projectApiUrl + '?status=' + state + 'Participation')
    ]

    try {
      const results = await Promise.all(
        urls.map(async (url) => {
          try {
            if (fetchCache.current[url]) {
              return fetchCache.current[url]
            }
            const response = await fetch(url)
            const data = await response.json()
            fetchCache.current[url] = data
            return data
          } catch (e) {
            console.error(e)
            return []
          }
        })
      )
      const combined = results.flat()
      setItems([...combined].sort(sortProjects))
    } finally {
      setLoading(false)
    }
  }, [plansApiUrl, extprojectApiUrl, privateprojectApiUrl, projectState, projectApiUrl])

  useEffect(() => {
    fetchItems()
  }, [fetchItems])

  useEffect(() => {
    if (alert) {
      window.scrollTo({
        top: 0,
        left: 0,
        behavior: 'smooth'
      })
    }
  }, [alert])

  const filteredItems = useMemo(() => filterProjects(items, appliedFilters, kiezradars, topicChoices, projectState), [items, appliedFilters, kiezradars, projectState])

  const projectsWithoutLocation = useMemo(() => {
    return filteredItems.filter(project => !project.point)
  }, [filteredItems])

  // Use visible projects for status when map is shown
  const hasVisibleProjects = visibleProjects.length > 0
  const displayItems = showMap && hasVisibleProjects
    ? visibleProjects
    : showMap && !hasVisibleProjects && filteredItems.length > 0
      ? [] // Show empty list when map has no visible projects but filters have results
      : filteredItems

  let status = nothingStr

  if (loading) {
    status = <Spinner />
  } else if (showMap && !hasVisibleProjects && filteredItems.length > 0) {
    status = noVisibleResultsStr
  } else if (displayItems.length > 0) {
    status = getResultCountText(displayItems.length)
  }

  const onClickSearchCompletedProjects = () => {
    const newFilters = {
      ...appliedFilters,
      projectState: ['past']
    }

    setAppliedFilters(newFilters)
    setProjectState(['past'])
    setParams(newFilters)
    // Tells child ProjectsControlBar to update
    setSyncTrigger(prev => prev + 1)

    setTimeout(() => {
      resultRef?.current?.scrollIntoView({
        behavior: 'smooth',
        block: 'center'
      })
    }, 100)
  }

  return (
    <div>
      {(error || alert) && (
        <div className="container">
          {error && (
            <Alert
              type="danger"
              title={error.title}
              message={error.message}
              onClick={() => setError(null)}
            />
          )}
          {alert && (
            <Alert
              type="success"
              title={alert.title}
              message={alert.message}
              onClick={() => setAlert(null)}
            />
          )}
        </div>
      )}
      <SaveSearchBanner
        isAuthenticated={isAuthenticated}
        isGuestUser={isGuestUser}
        showSaveSearchBanner={showSaveSearchBanner}
        searchProfile={searchProfile}
        searchProfilesCount={searchProfilesCount}
        appliedFilters={{ ...appliedFilters, projectState }}
        districts={districts}
        organisations={organisations}
        topicChoices={topicChoices}
        participationChoices={participationChoices}
        projectStatus={projectStatus}
        kiezradars={kiezradars}
        searchProfilesApiUrl={searchProfilesApiUrl}
        searchProfilesUrl={searchProfilesUrl}
        notificationSettingsUrl={notificationSettingsUrl}
        saveSearchBannerMarkUrl={saveSearchBannerMarkUrl}
        searchRunId={searchRunId}
        onSearchProfileCreate={handleSearchProfileCreate}
        onVisibilityChange={setBannerVisible}
      />
      <ProjectsControlBar
        participationChoices={participationChoices}
        organisations={organisations}
        districts={districts}
        topicChoices={topicChoices}
        kiezradars={kiezradars}
        appliedFilters={{ ...appliedFilters, projectState }}
        hasContainer={!showMap}
        onFiltered={({ projectState, ...filters }) => {
          setProjectState(projectState)
          setAppliedFilters(filters)
          resultRef && resultRef.current.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'nearest' })
        }}
        onResetClick={() => {
          setAppliedFilters(getDefaultState(null, { districts, organisations, participationChoices, topicChoices, kiezradars }))
          setProjectState(['active', 'future'])
        }}
        onSearch={onSearch}
        onAlert={setAlert}
        onError={setError}
        searchProfile={searchProfile}
        searchProfilesApiUrl={searchProfilesApiUrl}
        searchProfilesUrl={searchProfilesUrl}
        searchProfilesCount={searchProfilesCount}
        onSearchProfileCreate={handleSearchProfileCreate}
        onSearchProfileReset={() => setSearchProfile(null)}
        hideSaveSearchProfile={bannerVisible}
        setParams={setParams}
        syncTrigger={syncTrigger}
        isAuthenticated={isAuthenticated}
        isGuestUser={isGuestUser}
        projectStatus={projectStatus}
      />
      <div className={classNames('projects-list', !showMap && 'container')}>
        <h1 className="aural" tabIndex="-1">{pageHeader}</h1>
        <div className={classNames('projects-list__list-meta', filteredItems.length === 0 && 'projects-list__list-meta--no-results')}>
          <div
            ref={resultRef}
            role="status"
            className="projects-list__status"
          >
            {status}
          </div>
          <ToggleSwitch
            uniqueId="map-switch"
            className="projects-list__toggle-switch"
            toggleSwitch={() => {
              setShowMap(!showMap)
            }}
            switchStr={showMapStr}
            checked={showMap}
          />
        </div>

        <IconSwitch
          fullWidth
          className="projects-list__icon-switch"
          viewModeStr={viewModeStr}
          buttons={[
            {
              ariaLabel: showListStr,
              label: listStr,
              icon: 'fa fa-list',
              id: 'show_list',
              isActive: !showMap,
              handleClick: () => {
                setShowMap(false)
              }
            },
            {
              ariaLabel: showMapAriaStr,
              label: mapStr,
              icon: 'fa fa-map',
              id: 'show_map',
              isActive: showMap,
              handleClick: () => {
                setShowMap(true)
              }
            }
          ]}
        />
        <div
          className={classNames('projects-list__wrapper', showMap && ' projects-list__wrapper--combined')}
        >
          <div id="list" className="projects-list__list">
            {(showMap && hasVisibleProjects) && <h2>{visibleProjectsListHeaderStr}</h2>}
            <ProjectsList
              projects={displayItems}
              visibleProjects={visibleProjects}
              isHorizontal={showMap}
              showMap={showMap}
              topicChoices={topicChoices}
              loading={loading}
              showSearchCompletedProjectsButton={
                !(projectState.length > 0 &&
                projectState.includes('past')) &&
                !(showMap && filteredItems.length > 0) // if this condition is true then the button is being shown in the 2nd list
              }
              searchCompletedProjects={() => onClickSearchCompletedProjects()}
            />
            <div />
            {(showMap && filteredItems.length > 0) && (
              <div>
                {projectsWithoutLocation.length > 0 && <h2>{cityWideProjectsListHeaderStr}</h2>}
                <ProjectsList
                  projects={projectsWithoutLocation}
                  visibleProjects={projectsWithoutLocation}
                  isHorizontal={showMap}
                  showMap={showMap}
                  topicChoices={topicChoices}
                  loading={loading}
                  showSearchCompletedProjectsButton={
                    !(projectState.length > 0 &&
                    projectState.includes('past'))
                  }
                  searchCompletedProjects={() => onClickSearchCompletedProjects()}
                />
              </div>
            )}
          </div>
          {showMap &&
            <div id="map" className="projects-list__map">
              <ProjectsMap
                ref={mapRef}
                attribution={attribution}
                items={filteredItems}
                bounds={bounds}
                baseUrl={baseUrl}
                mapboxToken={mapboxToken}
                omtToken={omtToken}
                useVectorMap={useVectorMap}
                topicChoices={topicChoices}
                districtPolygons={districtPolygons}
                activeDistricts={appliedFilters.districts}
                kiezradars={kiezradars}
                activeKiezradars={appliedFilters.kiezradars}
                onVisibleMarkersChange={setVisibleProjects}
              />
            </div>}
        </div>
      </div>
    </div>
  )
}

export default ProjectsListMapBox
