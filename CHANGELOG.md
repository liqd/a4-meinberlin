# Changelog

All notable changes to this project will be documented in this file.

Since version v2308 the format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
This project (not yet) adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## v2612.2

### Changed

- Comments: restore the legacy comment layout and make the compact layout opt-in via `A4_COMMENTS_COMPACT_LAYOUT`

### Fixed

- Comments: restore missing translations for the legacy comment layout

## v2612.1

### Added
- Follow suggestion banner after submitting an idea/proposal or interacting with a project via comments, ratings or votes; shown to users only once per 30 days
- Initiators can add additional map layers from Berlin GDI
- Captcha: self-hosted Cap captcha for registration, guest registration, contact forms and polls
- Maps: "Show my location" button with a location marker on the project, map idea and Kiezradar maps
- Newsletter: preview the fully rendered email in a modal before sending, with
  desktop and mobile views, recipient count and a confirmation step. Includes a
  "Send test email to me" action using a ``[TEST]`` subject prefix. The preview
  uses the same email template as the actual send and includes the current,
  unsaved form values.
- Kiez: notifications for custom Kieze can be enabled with a toggle; a matching saved search is created automatically and kept in sync
- Add an "Add to calendar" button to event pages with links for Apple Calendar, Google Calendar, Outlook and an iCalendar (.ics) download
- Idea and map idea submission: multi step form with progress indicator
- Kiezradar: offer a save-search banner after a search. Logged-in users see it at most once every 30 days; logged-out users see it once per search run and can save the search automatically after logging in
- Add back View Live button to project detail, also to preview modal
- Polls: initiators can mark questions as mandatory; participants have to
  answer them before continuing or submitting

### Changed

- Idea, map idea and budgeting pages: show the sticky bottom participation CTA only after the top create CTA has scrolled out of view
- Migrate Python dependency management from pip/requirements to uv
- Kiezradar Bezirk filters now has Gesamtstädtisch at the top of the list
- Newsletter: when sending to followers of a specific project, info text displays how many followers
- Comments: adapt the compact comment layout and hide the textarea placeholders
- ESLint upgrade to v10
- React Router upgrade to v8
- Dashboard project duplication is restricted to projects the user may moderate
- Dashboard plan selection is restricted to plans in the user's groups

### Fixed

- Project create: remove the non-functional image upload field
- Image upload: restore the platform upload row while keeping the a4 Uppy behaviour
- Newsletter: project selection, preview and recipient count are restricted to projects in the user's shared groups
- Direct access to a project dashboard outside the user's group now returns an access-denied page instead of redirecting into the project
- Moderation: list comment replies as own items, keep moderator feedback in the
  parent card, and show the Moderation entry only in the burger menu.
- Moderation: show header images with placeholder fallback, add breadcrumbs and
  navigation entry, hide deleted comments, only show moderator feedback for
  comments and close the feedback dialog after saving.
- Moderation: update filter counts and tab links when filtering by content type,
  keep the selected content type when switching tabs, submit the project
  overview sorting on change, and fix the expand/collapse behaviour of long
  texts.
- Moderation: restore the "Add feedback" action label on idea cards and only
  show the expand toggle when it actually reveals more text.

### Security

- Fix stored XSS in notifications, project hero descriptions and offline event descriptions

## v2611.2

- Moderation dashboard for project moderators: review comments and ideas, mark as read or resolved, filter and sort, edit inline and delete comments


### Changed

- Poll editor: question list with expandable rows, reordering and inline delete confirmation

### Fixed

- Poll: compress question images before upload to prevent HTTP 413 errors
- Poll: only offer guest participation when the project allows it

## v2611.1

### Added

- Module tiles on the project page show a pill with the module type
- Registration: live password criteria checklist below the password field that marks requirements as met while typing
- Header: New login/logout button next to the menu
- Header: Login and registration open in a modal instead of navigating away, closing automatically on success
- Dashboard project preview modal with desktop/mobile device toggle
- Guest participation: visitors can participate as one-time guests in projects that allow it, and later convert their guest account into a regular account keeping their contributions.
- Image upload: Uppy-based modal upload with cropping and automatic resizing/compression for project, idea, map idea, proposal, plan and organisation logo images. The generic upload behaviour and templates live in adhocracy4; the design layer stays in this project.

### Changed

- Upgrade Wagtail to 7.4.4 (security fixes)
- Upgrade Celery, kombu, redis-py and hiredis to current versions
- Contact information section on idea and mapidea submission, matching the existing budgeting proposal flow: optional email (account or custom) and phone, with storage consent and privacy policy link; data only included in CSV exports
- Apply colour tokens (`#439c76`) via SCSS overrides sourced from `berlin_parcticipation.css` published styleguide
- Update `$primary` to `#439c76` for user-facing components (pills, buttons, status bar)
- Green `.panel--colored` background via SCSS override
- Green search submit arrow on hero search form
- Align homepage text/image teaser blocks with `modul-text_bild` image and text width ratio
- Remove border line above project detail hero below breadcrumbs
- Show hero image copyright on the image instead of below the description on project detail pages
- Align FAQ accordion item spacing and chevron icon with style guide
- Reduce space above grey content footer; set footer to-top link text to black and up-arrow circle to primary green
- Footer to-top link label: “Zum Seitenanfang” (was “Zum Anfang der Seite”)
- Full title on project detail page
- Project group members can now delete projects that have no participant contributions; content authored by other users blocks deletion for non-initiator group members
- Plan location (Vorhabenort) now supports line breaks: the input starts with one row and grows automatically, and the line breaks are shown on the plan detail page
- Project detail page: project details box now shows bold labels with regular-weight values

### Fixed

- Project timeline: offline events are labelled "Veranstaltung" and dated with "am"
- Project edit log: multi-line entries no longer overlap the following entry
- Notifications: restore missing toggle labels
- Project tiles: display project descriptions with HTML correctly
- Notifications: translate "link to event" and "at" in event notifications

## v2606.3

### Added

- Polls question images behind feature flag set to false

### Fixed

- Refactor inline js for back button blocked by CSP


## v2606.1

### Added

- Permanent sticky submit CTA on module detail pages (ideas, map ideas, budgeting)
- Redirect users back to the page they were on before logging in
- Confidential poll questions: participants can answer without seeing others' responses
- Bplan: now reuses `ExternalPhase` instead of the Statement phase to hold participation dates (existing phases re-typed via data migration)
- Bplan: initiators receive email on publish

### Changed

- Publish-results reminder emails are only sent to initiators involved in the project (admin log).
- Poll dashboard and detail styling for confidential questions

### Fixed

- Module phase swiper: show only one prev/next icon per button
- Private projects API: unauthenticated users cant see metadata of just created Private Projets anymore
- bplans: if no bplan url is given on draft, link in notification email falls back to dashboard edit url

### Removed

- Bplan: legacy Imperia statement embed code from the API and dashboard
- Bplan: obsolete `bplan_get_location` and `bplan_auto_archive` management commands
- Bplan: deprecated `identifier` field from the dashboard edit form, the API, and the project list serializer
- Bplan API docs: legacy Imperia integration section and Imperia-only field notes
- Bplan: legacy `Statement` model and database table, its submission form, views, signal, notification emails and templates
- Bplan: Imperia-only `bplan_id` and `image_url` API fields (Diplan sends `tile_image` as base64)
- Bplan: `is_diplan` model field (all Bplans are now Diplan-only)

## mB-v2605.1

### Added

- Initiator reminder to publish project results.
- Admin and management command to trigger reminder to publish project results (same rules)
- In-app notifications for offline events to have different text with link to project and module

### Changed

- Upgrade Wagtail to 7.4 (LTS)

## mB-v2604.1


### Fixed

- HTML errors

### Changed

- Project and plan tiles: placeholder tile image copyright shows Senatskanzlei Berlin
- Kiezradar: Sections in ProjectsList when Map is displayed - 2nd list for "city-wide" projects
- A11y improvements

## mB-v2603.1

### Fixed

- Pagination positioning
- Youtube embedding (dsvgo repo)
- Padding of copyright text in ProjectTile

### Changed

- Kiezradar map district borders and masking
- Kiezradar: Zooming / Panning on Map updates the list of Projects based on visibility
- Notifications page: links to saved searches and followed projects
- Email footer: updated links and legal text


## mB-v2602.3


### Fixed

- Kiezradar: First load now already shows correct number of results
- Correct Translation for Likes Plural

## mB-v2602.2

### Changed

- Uses a4 branch-off temporarily: jp-26-02-hotfix-offline-events. To be reverted on next release.

### Fixed

- Email notifications for offline events happen exactly one time, once the event is 72 hours away and include correct name, time, and link

## mB-v2602.1

### Changed

- update a4

## mB-v2601.1

### Fixed

- Translation for kiezradar organisation search "No matches found"
- Translation for Likes/Dislikes on CardStats used on map and Map with Ideas
- Translation for validation error generic message
- CKEditor image aspect ratio options (4:3 and 2:1) Bug
- Bug for deleted ContentTypes in Notifications (Actions)
- Allow tile_image in Bplan to be blank null
- Improve Accessibility
- Add back pagination css deleted for burgermenu

## mB-v2512.2

### Added

- Followed Projects Page at /account/followed-projects
- CSS styles for CKEditor image aspect ratio options (4:3 and 2:1)

### Changed

- Make tile_image field optional in DiPlan API - Bplans sent without an image automatically receive the placeholder image
- Password visibility toggle added to login and signup forms
- External projects/plans show icon to indicate external link
- Offline Event is now A Module
- Option to select plans from different organisations in projects
- Burgermenu design updated
- bplan api: deprecate `bplan_id` identifier field, add `administrative_district` shortcode field to use instead
- Update Django to 5.2
- Project creation form descption max characters of 170

### Removed

- Removed Old project-based OfflineEvent Model, Views, Templates and Tests.

### Fixed

- Kiezradar filter projects by organisation
- Kiezradar show projects/plans with the same name in Projects List
- Kiezradar kiez creation race condition prevented
- Accessibility improvements regarding alternative texts
- Accessibility improvements regarding semantic structure and adaptability
- Accessibility improvements regarding structured navigation and consistent focus indication
- Project Tiles grid layout fixed, tiles have consistent height
- Accessibility improvements, keyboard navigation of lists and popups, aria labels
- Alignment of checkboxes, labels and helptext
- Translate paginationText (Show more results...) in Typeahead filter (Kiezradar - organisations)
- Translate dashboard error alerts

### Added

- Initiators can delete projects with no contributions
- Frontend validation for registration and login forms, as well as Kiez selection form, for improved accessibility in the case that required fields are not filled out

## v2509.1

### Added

- New Address Search api client apps/geodata/geosearch_client [PR #6537]
- Showing Map for Modules where Map is the default view now (#738)
- Add generic OpenApi Documentation at /api/docs

### Changed

- Address search endpoints, properties like strname -> street_name
- Make tile images 4:3 (#716)

## v2507.1

### Added

- Added a Line Wrap for the Organisation Name in Desktop View after ~40 Characters
- custom management command for clearing projects and plans cache
- Scroll to top of list when changing page in item lists


### Changed

- how to set the request inside the context for the breadcrumbs
- In Kiezradar, when the user clicks 'filter', the page will auto scroll to the results
- Timline is now Step-based (desktop only) instead of using a scroller (#630)
- Move alerts to top of page
- Remove breadcrumbs from blueprint dialog dashboard.
- Remove Button for a Custom Kiez now named Remove + diffrent Trash Icon for consistency
- Changed wording of deletion alerts (Saved Search, custom Kiez) to make them consistent
- Sort 'Followed Projects' by date descending
- Scroll to top of page when user Saves a Search
- Correct tab focus styling on answer navigation arrows
- Helper functions for notifications handle invalid dates in meinberlin/react/account/notification_data.js
- emails: add default sender "meinBerlin" <no-reply@mein.berlin.de> so sender is named in clients like gmail
- emails: added striptags to email subject containing project name and kiezradar name so special characters display properly
- emails: added white background mB logo
- search profile notification email: updated text in German and English
- apps/projects:statistics topic/maptopic no longer get counted as ideas

### Fixed

- Styling for dropdown menu in archived proposals
- Custom Kieze dont get Notifications for Projects without Points anymore. #622
- Fixed styling of checkbox form fields
- When getting Notifications for External Projects these now provide the external Url (#773)
- Show pagination also on mobile
- scrolling issue when clicking previous and next buttons
- Highlight kiezradar as active in menu when on that page
- set correct font weight for plan tiles on maps
- removed plan description from tile as it is a CKeditor field
- Allow navigation between text review chapters
- fix swiper pagination bullets for multi-phase participatory budgeting wrong size on ios safari due to shadow dom, by adding inline css injection
- notifications newer than 180 days being deleted instead of older than 180 days
- disable previous/next buttons on item lists in paginations when there is no page


## v2504.3

### Added
- dispatch mixin to display statement form instead of project detail page

### Fixed
- translation typos

## v2504.2

### Fixed

- Updated heroimage alias to represent frontend representation of 1000x500px
- not being able to use the scrollbar in the MultiSelect dropdown
- wrong translation string causing a doubled helptext

### Changed

- wrap image thumbnailer method within a try/except block to handle corrupted images
- a4 resolved hash in package-lock.json to force latest a4 version
- plans admin changed to GISModelAdmin
- planSerializer to return status of 2 in case it's 1 (because for projects: 2 == "past") for consistency

### Added

- logo_horizontal.svg to fix crash on embed pages

## v2504.1

### Added

- template tag for breadcrumbs

### Removed

- static breadcrumbs

### Changed

- project admin model to GIS admin model to render the map in the django-admin dashboard


## v2503.1.2

### Changed

- notifications signal calling the task for search profiles. Task is now wrapped in a transaction commit, to trigger the task ony after the object that gets passed as parameter is saved in the db.
- project-search: add bplan identifer to search field


## v2503.1.1

### Changed

- update translations

## v2503.1

### Changed

- Renamed blueprint-picker.js to blueprint-dialog.js, completely removing Bootstrap and jQuery dependencies in favor of vanilla JavaScript with the native HTML dialog element
- Fixed issue with body element being modified by Bootstrap modal code
- Added proper AJAX request handling with `X-Requested-With: XMLHttpRequest` header to ensure only dialog content is loaded
- Refactored modal in `nav_modules.html` to use native HTML `<dialog>` element for better performance and accessibility

### Added

- `/components_dashboard/_blueprint-dialog.scss` for styling the native dialog component- Added district, organisation, description and topics to kiezradar (project overview) search.
- render_module_insights template tag for rendering insights/stats per module
- timeline include for representation of project modules & events
- add vorhaben tile

### Fixed

- Kiezradar serializer by including dict value for point field (fix comes from adhocracy4)
- search profile filtering with postgresql full text search
- kiez update issue when user has 5 kiezes

### Removed

- get_num_entries template tag


## v2502.1

### Changed

- Restyled `Filters` component and added filter button
- added project status model instead of a field to be able to store a list of project statuses inside a search profile
- added some more options to actionable list component
- added prop to have the label of a toggleswitch on the right
- update Berlin Online css file
- remove local versions of Berlin Online JS files and add new version via a script tag
- remove un-needed packages from package.json
- update stylelint to 16.11.0
- update stylelint-config-standard-scss to 13.1.0
- fix new stylelint warnings
- renamed component_library to dashboard_component_library and non dashboard components
- Style `StatisticsBox`
- Add $primary green color to statistics progress
- updated references to old notification and newsletter flags
- refactored some of the js logic for notification settings
- wording for notification settings page
- new a4 rating component used for support buttons in budgeting
- updated font awesome from v5 to v6
-
- made button block fullwidth on palm breakpoint
- update wagtail to 6.0.x
- update wagtail to 6.1.x
- update djangorestframework to 3.15.1 as required by wagtail 6.1.x
- update wagtail to 6.2.x
- update wagtail to 6.3.x LTS
- replace wagtails ImageChooserBlock with the more accessible ImageBlock
- Converted alert component to a static info box `contrib/templates/meinberlin_contrib/components/`
- Removed dismissible functionality (close button)
- Updated ARIA semantics from `role="alert"` to `role="status"`
- Info box visibility now toggles based on project publication state- Updated module page forms to feature a grey background container and buttons, aligning with the BO style guide (e.g., the proposal form now uses the "form--base panel--heavy" classes for consistency).
- Relocated follow.scss to a4-follow.scss within the adhocracy folder, indicating that it overwrites styles for an A4 component.
- updated the design of `templates/account/login.html` and `templates/account/signup.html`
- Update styles to reflect the Modal.jsx refactor in adhocracy4
- Changed categories select to `MultiSelect`
- Style “Show on Screen” link
- Changed `CategorySelect` and `QuestionForm` CSS classes to [styleguide.berlin.de form classes](https://styleguide.berlin.de/patterns/09-vertical_marketing-page-element-forms/09-vertical_marketing-page-element-forms.html)
- IconSwitch now always has full width on mobile
- IconSwitch title is now optional
- Search pills on project overview are now shown for all separate items
- resetting the form now happens on click not on click and then submitting the form
- favicons for BO one (story !7629)
- replaced the old datepicker with flatpickr
- make flatpickr instances aware of each other (e.g. for start and end phase of
  a module, you can't choose an end date which is earlier than the start date)
- add a time-only datepicker to the time field
- Change plan detail page styling
- project_detail header to BO herounit-image-with-aside !7701
- `styles_user_facing/_variables.scss`
- update django-ckeditor-5 to v0.2.13-liqd
- refactor ParagraphForm.jsx to work with the changed api in django-ckeditor-5
- CardMeta: removed ref number and updated the date helper to new date format and updated wording
- CardStats: use bold tag as per the design and update all tests where stats rendered
- Pill: change text colour inline with design
- platformemail_form template: change extend from base to dashboard as it is part of the initiator interface and therfore shoudl not be BO styled
- redesign rating and comments
- updated a4forms/form_field.html to be identical to the old
  meinberlin_contrib/form_field.html
- update all dashboard forms to use a4forms/form_field.html instead of the new
  redesigned meinberlin_contrib/form_field.html, fixes the broken styling in
  dashboard forms
- updated navigation for burger menu
- Replaced instances of `<a href="/">` with `<a href="{% url 'wagtail_serve' '' %}">`to fix linting errors
- update celery to 5.4.0
- make post_save and post_delete signal for external projects, plans and
  projects reset the cache instead of deleting it.
- use delay_on_commit() to call celery tasks to prevent race conditions, adjust
  tests
- replace old django ckeditor fields with TextField in migrations to allow the
removal of the django-ckeditor package
- refactored ListItemBadges.jsx to remove the moderator_status from the list
- create reusable `moderator_form.html` snippet and update moderator form templates
- add two new helper/utility classes `.mt-1` `.mb-2`
- increase (overwrite) `.formgroup__help` font-size to 14px- added/changed styling for comment filters and form according to styleguide
- renamed _select.scss to _a4-select.css to reflect the move from mB to a4
- updated imports for ControlBarDropdown and ControlBarSearch to reflect the
  move from mB to a4
- project_detail changes tabs to new style and used wcag recommended structure https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-automatic/ used BO js for functionality
- add new tab styling and move old to component_dashboard
- add edit link styling using same system as BO styleguide
- ProposalViewSet now extends IdeaViewSet to simplify code structure (#7833)
- Implemented redesign for phase info according to BerlinOnline styleguide
- Refactor files in templates/a4modules
- Optimized Swiper integration
- `imghdr` support was deprecated in python, so now we use `python-magic` and built-in `mime` to check the filetype of images files for bplans created using the API.
- move all react components to separate react folder structure and update webpack paths, documented in wiki
- modified `form_submit_flex_end.html` to add secondary link
- modified `form_submit_actions.html` to add optional button text
- simplify wording on form submit buttons
- unify dropdown and refactor following files: dropdown.js, _dropdown.scss, item_detail_dropdown.html, user_indicator.html, _user_indicator.scss
- Generate actions for moderator remarks and ratings
- redesigned poll module
- moved and renamed `components/poll.scss` to `meinberlin/assets/scss/components_user_facing/_a4-poll.scss`
- updated `styles_user_facing/_variables.scss`
- removed `components/radio.scss` from `styles_user_facing.scss`- moved Card components to own folder as seemed more tidy
- added headline to mapswitch as part of design and used different BO classes for additional styling
- removed django filters from list view
- adapted `chapter_detail.html` and `paragraph_detail.html` to redesign
- simplified `nextprev.html`
- deleted `document.scss` as styles not needed anymore- **Breaking Change**: Renamed `DocsBlock` into `AccordionBlock` on `cms/blocks.py` for consistency.
- Modified `AccordionBlock` to support dynamic heading levels based on context. It now adjusts between `h2` and `h3` depending on whether it is used as a standalone block or within a list.
- Updated the `accordion_list_block.html` and `accordion_block.html` templates to accommodate the new `AccordionListBlock` structure and dynamic heading levels.
- `_accordion.scss` has been renamed to `collapsible-fragment` to reflect the respective template and located to a new `/ck-editor` subfolder in `components_user_facing`.
- The `details.scss` file now handles styling for the `<details>` barebones element, adopting a more semantic HTML approach.
- add ckeditor text size css to make text sizing work
- add <i> tag to `collapsible-image-editor` Bleach config to allow italic text
- Refactored the label class in ModeratorStatus.jsx for improved clarity and modularity.
- Cleaned up templates/meinberlin_contrib/item_detail.html
- moved Pagination from /budgeting to /contrib
- TypeaheadField styling
- variants for the control bar
- updated @testing-library/* packages to get rid of deprecation warnings
- Moved `is_answered` update logic to `QuestionModerator` component
- removed idea-list-item template and exclussive associated styles and deleted from component library
- move remaining list-item styles to components_dashboard where they are still used in project list and some form lists
- remove pagination include from list templates
- add BO classes to Pagination.jsx so it conforms to styleguide
- move pagination.scss to components_dashboard as not needed usersides anymore
- update components_dashboard and components_userside lists to better rflect what is used where and what has already been touched
- styled navigation on account dashboard to look like tab navigation
- removed warning from ModeratorStatus.jsx- Fixed incorrect use of `rem` values in old variables to ensure proper functionality in `em`-based layouts.
- plan and project detail pages- moved LocaleInfoMixin from ideas to contrib
- **BREAKING CHANGE** A database with geospatial support is now required (e.g spatialite, postgresql with postgis)
- Migrate the point field of the `Plan` model to GeoJson
- Use the new `PointSerializerMixin` in Bplan, ExtProject and Plan Serializers
- refactor (scss/components_user_facing/_details.scss) to update global element selector to class `.details`- made title for module detail page h1 instead of h2
- make `name` field on SearchProfile optional as users can only change it after
creation and it makes accommodating the auto-naming scheme easier
- changed unused `project_thumbnail` thumbnail alias to reflect the new teaser
- moved `/components/_alert.scss` to components_dashboard folder
- New design for platform mail form
- sender field is now required to prevent issues with email clients
- CKEditor styling for redesign
- change default values for fields in platform email form
- adapt bplan api to the requirements for the diplan system
  - add a new field `is_diplan` to the bplan model to be able to differentiate
    between old bplans from imperia and new ones from diplan
  - add the `point` field to the serializer as we no longer need to get it from
    the bplan map for bplans coming from diplan
  - calculate the district from the bplan identifier instead of getting it from
    the bplan map
  - keep compatibility with the imperia system for now but annotated code which
    can be removed once the transition to diplan is completed
  - update the bplan api documentation
  - add a `bplan_id` field which will replace the `identifier` field once the
  switch to diplan is done
  - remove char limit for name and description field, instead truncate text if
  too long
- renamed `/components_user_facing/_account.scss` to `/components_user_facing/_narrow-wrapper.scss`
- adapted `templates/account/signup.html`, `templates/account/login.html` and `templates/account/password_change.html` respectively- allowed certain attributes for iframes to make fullscreen possible
- styled ck iframe embeds with aspect ratio
- show live streams even when phase is over
- new style for mailings
- removed HTML from mailings when using a text-only client
- update module tiles to resemble the new design
- refactor status bar to show a projects time status (or a module time status, its flexible!)
- changed ``question_present_list.html`` according to new design
- simplified ``PresentBox.jsx`` and ``QuestionPresent.jsx`` and changed from class component to component
- Offline Event get absoulute url now points to that new detail page
- ckeditor accordion template to Berlin Online markup with small a11y additions ref: https://www.w3.org/WAI/ARIA/apg/patterns/accordion/examples/accordion/ [7274]
- make the captcha js listen to both DOMContentLoaded and a4.embed.ready
- moved logic out of MultiSelect into useCombobox hook
- Cleaned up `meinberlin_contrib/item_detail.html` and `components/_item_detail.scss`
- Separated dropdown into `item_detail_dropdown.html` for further refactoring.
- Initialized `dropdown.scss` on style_user_facing and refactored old code.
- kiezradar one-to-one field in SearchProfile model
- Removed vanilla leaflet from project overview and use react leaflet instead
- Deprecate PlansMap.jsx
- Make project overview span whole screen
- Updated buttons on multiple account pages with new snippet `form_submit_flex_end.html`.
- Relocated follow.scss to a4-follow.scss within the adhocracy folder, indicating that it overwrites styles for an A4 component.

### Added

- Added new `LikeCard` component
– Added `LikeCard` component to `QuestionModerator` and `QuestionUser` components
- Style shortlist pill
– Style moderator buttons
– Change moderator buttons text
– Allow moderators to like
– Add questions count
– Added categories conditional
- Added Berlin polygon boundary to `KiezradarMap`.
- Add `page_size_query_param` to APIPagination to allow fetching all items (e.g.
  required for the map)
- user action bar that changes depending on whether a user is logged in or not
- added ghost button
- block for new landing page
- functions for the project overview to get its default state based on if a search profile exists or not
- functionality to load a search profile's preset filters into project overview
- View for notifications
- new components for setting notification
- Added `SaveSearchProfile` component for saving search profiles
- Added map and radius slider when editing kiezradars.
- Radius and point (latitude and longitude) now saved to kiezradar.
- added details to project detail like organisation, status, topics and district
- added a4 alert to ``QuestionForm.jsx``
- new notifications settings model to allow for a fine grained control over notifications per user
- endpoints to read and update notification settings
- new proposal style button, used for CTA in budgeting ideas (support, vote)
- service-panel including a new modifier to keep the main part centered
-
- Added teaser block
- Grid view for module tiles
- template tag for sorting modules into: running, upcoming, ended
convert ideas list to react component:
- added /ideas to /react folder: new files IdeaList.jsx, IdeaList.jest.jsx
- initialized in templatetags/react_ideas.py
- Introduced a reusable snippet `form_submit_actions.html` to enhance consistency and maintainability across forms.- github workflows for dev
- added a duplicate of form_checkbox_field (`a4dashboard/includes/form_checkbox_field.html`) to maintain old styles for the dashboard- New CSS classes following `a4-modal` prefix convention- Added search profile alerts to `ProjectsListMapBox` component.
- Added `DeleteModal` to `SearchProfile` component.
- Added `MultiSelect` moderator filters
- Added info-bar-block
convert mapideas list to react component:
- added /mapideas to /react folder: new files MapIdeaList.jsx, react_mapideas_init.jsx,
- initialized in mapideas/templatetags/react_mapideas.py and webpack.common.js
- testing MapIdeaList.jest.jsx
- Added `DeleteModal` component for deleting kiezradars.
- Added `.form-check-input` styling overrides
- viewset for maptopicprio list by extending that for topicprio and filtering with template tag
- entry point and template tag for maptopicprio
- create react list component utilising card* components and use in maptopicpriolist and topicpriolist
- add test for maptopicpriolist component
- refactor idealist to also use list component
- IconSwitch to live questions
- new scss file for live questions
- Wagtail block and logic to choose a project instance
- imports for BO style libraries and css, favicon, logo files locally (story !7629)
- local versions of BO js files and updated linting and imports (story !7629)
- local version of Fontawesome and update README to explain style library chaoices (story !7629)
- get_footer managment command and tag to import BO portal footer add to template (story !7626)
- periodic_footer_update task (story !7626)
- search profiles organisation, district, project-type, topic names in the serializer returning values
- new search profile notification field
- Added `Modal` component for when logging in on project overview.
- extra serializer field for plan's published_projects
- extra test for plan views with topics and published_projects
- different style.scss sheets depending on if BO or a4 (dashboard) pages with if statement in base.html to load depending on url, will need adjusting
- `styles_user_facing/variables/` folder with smaller variables files `_breakpoints.scss`, `_colors.scss`, `_fonts.scss` and `_spacing.scss`
- Added `scss/dollar-variable-empty-line-before` rule to Stylelint configuration to enforce an empty line before SCSS variables.- add max resolution (650, 650) to organisation logo
- add settings to restrict upload file size for django-ckeditor-5
- correct structure for skiplink to base.html inline with lighthouse recommendation
- Bootstrap support for modals and dropdown due to dependencies with a4
- viewset for topicprio list and filtering with template tag
- react list component utilising card component to topicprio list template with webpack entrypoint and template tag
- Cache for public projects, external projects and plans duplicating the view projects-list
- Scheduled resetting cache for public projects, external projects and plans every hour
- add select_related to external project queryset to save a query per project
- add select_related and prefetch_related to plans
- add topics to prefetch_related for projects
- new file react/contrib/ModeratorStatus.jsx which creates a new component Moderator Status, decoupling status from the badges list
- new file components/_moderator-status.scss as a separate stylesheet
- new dev dependency `@testing-library/jest-dom` on package.json
- BO header template code and setting to include a11y information in wagtail and logo files (story !7630)
- added generic form elements (input, select) to react/contrib/forms
- new css component _a4-control-bar-search
- a new IdeaViewSet, a serializer and filters for ideas to be able to fetch
 comments via js (#7833)
- meaningful labels where context was provided by placeholders before
- ID for the main label of a RadioSelectWithTextInputWidget
- Introduced new CSS file assets/scss/components_user_facing/_phase_info.scss for specific styles
- viewset for kiezkasse list by extending that for idea and filtering with template tag
- entry point and template tag for kiezkasse
- add test for kiezkasselist component
- {{ block.super }} to extra_css tags to ensure all templates do not overwrite the base styling added in base.html and base_dashboard.html
- add custom `components_user_facing/_form_submit_flex_end.scss` - Styling for project detail box
- Added kiezradar 5 limit exceeded alert
- Notification model to track notifications per user and whether they have been read
- Serializers & Endpoints for notifications to be consumed by the frontend
- Endpoints for marking notifications as read
- Task to delete old notifications
- Aggregated notifications for ratings
- extra context in paragraph detail view
- added ControlBar component to CardList component for react filtering on all the lists [7861]
- **New Block**: Introduced `AccordionListBlock`, a new block type for rendering a list of accordion items. This block allows multiple `AccordionBlock` instances to be grouped and displayed as a list of accordions. Includes an optional `list_title` field for the list header.
- Added `_accordion-list.scss` to the `/components_user_facing` folder to style the new accordion list component.
- function and styling in Card component to mimic Berlin Online lick and title click behaviour with test (#7760)
- Separated the moderator feedback into its own template (templates/meinberlin_contrib/components/moderator_feedback.html) for better organization.
- Created a new stylesheet (scss/components_user_facing/_moderator_feedback.scss) specifically for the moderator feedback for improved maintainability.- Helper for comparing arrays
- ProjectsControlBar, a copy of ControlBar made to work with client side filtering
- a css class `.container` for aligning content inside the content column
- MultiSelect, an accessible MultiSelect component that works controlled and uncontrolled
- client-side in-memory caching for fetching projects on the overview page
- added @testing-library/jest-dom setup, as its been in the project already anyways
  - allows for some cool new expect matchers, see https://github.com/testing-library/jest-dom
  - just dont use anything thats based on css, as our tests dont include styles
- converting budegting list item to Berlin Online card and seperating out the list item styles (for the dashboard) and add list_card styling component (for the user side) [7702]
- Added `Kiezradars` component and related components, allowing creation and editing of kiezradars.
- new user indicator for user side pages with custom js functionality mimicing the language dropdown functionality from the BO stylguide useing our own vanilla js #7840
- an include of BO breadcrumb template code to base.html with wagtail template tag for all cms page breadcrumbs (!7681)
- BO breadcrumb template code with logical site tree structure to all project/plan/container templates that user interacts with (!7681)
- hover style for rating buttons
- active style for rating buttons
- added management command to create fake comments for testing
- create project information page
- hero component
- contact snippets
- API for map list ideas
- MapPolygonMixin which adds the module polygon to the API
- Added `GroupMultiSelect` component
- Added kiezradar project filtering
- BO landmark page classes to all user side pages !7628
- UI states for upcoming and ending projects on project tiles
- adapted UI for plan tiles
- Separated the moderator notes into its own template (templates/meinberlin_contrib/components/moderator_notes.html) for better organization.
- Created a new stylesheet (scss/components_user_facing/_moderator_notes.scss) specifically for the moderator notes snippet for better maintainability.
- Added extra variables for icon color on (scss/components_user_facing/_variables.scss) with `icon-` prefix
- refactored map switch component out from control bar into a new component "icon-switch"
- updated BO styles
- added BO styled toggle switch on project overview
- add a new field `number` to SearchProfile which indexes the search profiles per
  user
- add auto-naming to SearchProfiles for unnamed search profiles
- project teaser block in wagtail
- introduced a reusable snippet `alerts.html` to enhance consistency and maintainability across alerts and prevent code duplication.
- added snippet to `project_detail.html`, `module_detail.html`, `base.html`, `idea_create_form.html`, `idea_update_form.html`, `image_upload_widget.html`, `topic_create_form.html`, `topic_update_form.html`, `proposal_create_form.html`, `proposal_update_form.html`, `mapidea_create_form.html` ,`mapidea_update_form.html`
- added alert__headline, .alert__content  and alert__text to `/components_user_facing/_alert.scss`
- Added `SearchProfiles` component for kiezradar search profile list view
- new footer snippet to enable headings and BO content footer template, replacing old footer (story !7627)
- a4 prefix to follow styling after a4 refactor (story !7618/7701)
- show point field for bplans in the django-admin
- timeline include for representation of project modules & events
- added pill for live stream status
- mechanism for adding new attachments to all mailings
- Style for new account setting forms
- added a new scss component `actionable-list` where we have a list of items that the user can take an (or multiple) actions on
- added mein berlin logo in white
- added classes to ``_live_questions.scss``
- added variables to ``styles_user_facing/_variables.scss``
- Event detail page
- list for events on project detail page
- Added the plans (Vorhaben) checkbox to the plans filter.
- padding overwrite for form-check outside `.panel--heavy` containers
- Added `PushNotificationToggle` component for kiezradar search profile list view
- Added icons for private and semi public projects in the `ProjectTile` component
- add captcha to bplan statement form
- celerybeat hourly periodic task for footer update
- AutoComplete component with accessible aria combobox pattern
- useDebounce to allow for debounced callbacks that are only called after a certain amount of time has passed
- useCombobox to handle keyboard navigation and selection
- ProjectsMapSearch component to allow for searching by address on the map
- kiezradar app
- SearchProfile model with fields:
	- name, description, disabled, status
	- m2m relations for districts, project-types, topics, organisations
	- FK relation to user, query
- KiezRadarQuery model, same instance can be added to many search profiles
- serialiser with custom create() and update() methods for the m2m relations
- api view for searchprofile
- populate the db with project participation types
- Created a new assets file `contrib/assets/dropdown.js` to handle generic dropdown functionality- KiezRadar model, serializer, view and api for radius based filter in kiezradar app
- styling for widget--numberinput
- Added $text-inverted variable for white text color on dark background
- colored panels block in wagtail
- Introduced a reusable snippet `form_submit_flex_end.html` to enhance consistency and maintainability across forms.
### Removed

– Removed `InfoBox` component from live questions area
- removed CallToActionBlock
- Removed react_questions_statistics.jsx
- old notification and newsletter flag fields from user
- Removed InfographicBlock
- removed no longer required `use_json_field` from wagtail pages
- MapTeaserBlock
- Removed unused `.live_questions__char-count` and `.live_questions__anchor` classes
- Old tab navigation from live questions
- removed storefront code as its obsolete now
- old header styling (story !7630)
- old footer styling (story !7627)
- `assets/scss/components/rating.scss`- userindicator (blue bar)
- Word count plugin from CKEditor 5
- django-ckeditor package
- **Breaking Change** moved the Select component to a4
- **Breaking Change** moved the ControlBarDropdown component to a4
- **Breaking Change** moved the ControlBarSearch component to a4
- removed css for a4-forms__select__wrapper from the user facing css
- placeholders from allauth input fields
- deleted user_indicator.js- **Breaking Change**: The previous standalone implementation of `AccordionBlock` is now deprecated in favor of the new `AccordionListBlock` structure for lists of accordions. Existing templates using the old `DocsBlock` standalone format need to be updated.
- Removed old CSS styles associated with the previous accordion implementation. Styles related to `_accordion.scss` and outdated approaches have been deprecated.
- old Plans JSX
- react-cookies dependency
- commented out offline event detail template as appears to be unused (!7681)
- thumbs up/down icons in ratings because they are now in a4
- Removed outdated breakpoint variables (`$breakpoint-xs`, `$breakpoint`, `$breakpoint-md`, `$breakpoint-lg`, etc.) as these `min-width` and `max-width` queries no longer align with the redesign requirements.
- image with aside (replaced with hero)
- Module-Detail navigation
- removed messages class, @use "sass:color", $messages-margin-bottom form `/components_user_facing/_alert.scss`- styling for the video-wall that previously was packaged through webpack
  - will now be styled in first party css
- Fields for notifications and newsletter from profile form
- a4-select.scss and renamed to a4-forms.scss
- `form-check` padding overwrite in `form.scss`- form field with addon template
- ImageCallToActionBlock

### Modified

apps/ideas/templates/idea_list.html to render new idea list react componentapps/mapideas/templates/mapidea_list.html to render new idea list react component- react/contrib/ControlBar.jsx to include new styling and layout
- switched webpack devtool to generate sourcemaps for dev mode

### Fixed

- incorrect version pin of djlint
- Kiezradar serializer by including dict value for point field (fix comes from adhocracy4)
- Bug where tile_image was being used instead of image_url.
- fixed linting in: `project_bplan_detail.html`, `project_detail.html`, `module_detail.html`, `base.html`
- fix form submit for document / text commenting dashboard view not reloading on submit

### Change

- removed old breadcrumb code from idea/proposal detail, create and moderate templates
- removed old class names from idea/proposal detail, create and moderate templates

### Updated

- a4 tag for follow refactor (story !7618/7701)


## v2404.1.2

### Changed

- update a4 to mB-v2404.1.2

### Fixed

- fix categories can't be saved without icon

## v2404.1.1

## Added

- add script to auto-generate changelog from changelog files

## Changed

- update dependency black to v24.3.0
- update dependency django to v4.2.11
- update dependency gunicorn to v22
- update dependency postcss to v8.4.38
- update dependency redis to v5.0.3
- update dependency sass to v1.72.0
- update dependency sass-loader to v14.2.0
- update dependency wagtail to v5.2.4

### Fixed

- fix secondary filter button having the wrong color on small devices

## v2402.1.4

### Fixed

- fix problems preventing .doc and .docx uploading in ckeditor5

## v2402.1.3

### Added

- added option in ckeditor to open links in new tab

### Fixed

- add migrations for offlineevents and plans to make existing iframes appear in
  the new ckeditor5

## v2402.1.2

### Fixed

- fix group members not being allowed to upload files via ckeditor5
- disable iframes in the project result tab to prevent them from loading if js
  is disabled

## v2402.1.1

### Changed

- update translations

### Fixed

- add missing template for email verification page

## v2402.1

### Added

- celery beat for configuring scheduled tasks from django admin
- pyenv version in gitignore
- djlint linter for django templates to ensure code cosistency and avoid issues when using external code e.g. incorrect quotation marks
- adds support for celery task queues with a redis message broker
- adds makefile commands for starting and status checking of celery worker processes
- settings: move A4_PROJECT_TOPICS to Enum class
- apps/plans: topics as an m2m relation to plans, replacing django-multiselectfield
- apps/projects: topics from TopicEnum, topic form and serializer for projects
- logger in apps init file
- management command devtools for creating fake data for testing API performance.
- custom migration to make iframes work with ckeditor5
- added dependency beautifulsoup4
- add helptext to paragraph form in documents/text review
- add helptext for maptopicprio ckeditor5 field
- add helptext for topicprio ckeditor5 field
- add helptext for offlinevent ckeditor5 field
- enables caching for api endpoints `api/{plans,extprojects,projects}/`
- caches are expired by signals and by periodic tasks, for details, see `docs/api_caching.md`
- pyenv support for the make clean command and removing python packages in the README
- test helper for getting emails by email address and subject

### Changed

- Django from 3.2.20 to 4.0
  admin short description to admin desplay decorator
  delete custom function moved to the method form_valid according to Delete Generic Views upgrade
  url patterns
  USE_L10N is by default enabled
  ENGINE from postgresql_psycopg2 to postgresql
  new migrations for relations
- Django from 4.0 to 4.1
- Django from 4.1 to 4.2
  settings/production.py: change to STORAGES
  apps: add update_fields for models' custom save()
  apps/votes: change index_together to indexes (generates a migration)
  requirements: update psycopg to v3
- Updated pull request template for improved clarity and efficiency.
- Introduced "Describe your changes" section.
- Added items to "Tasks" checklist.- replace django-ckeditor with django-ckeditor5
- disable browser-side form checks for forms which use ckeditor by adding
  `novalidate` to them This is necessary as ckeditor form fields which are
  required will block form submission otherwise.
- update and move helptext for plans ckeditor5 field from model to form
- update and move helptext for newsletter ckeditor5 field from model to form
- update and move helptext for plattform email ckeditor5 field from model to
  form
- update a4 to aa44c6c7f75428cc54988762ad333001596c6019
- add image validator which validates that all img tags have the alt attribute
  set to all ckedito5 fields
- made follow button always shown, not just when logged in
- redirect to login page when clicking follow button and not logged in
- classes and styling class ref for buttons so they work with new a4-prefix classes and follow refactor
- apps/livequestions: remove richtext templatetag from module description in
  question_module_detail.html
- wagtail upgrade from 4.1.6 to to 5.0 gradually
  - 4.2
  - WagtailImageField extend's Django ImageField to use Willow, new migrations
    - wagtail/images/migrations
      - 0025_alter_image_file_alter_rendition_file
    - wagtail/migrations
      - 0079_rename_taskstate_page_revision
      - 0080_generic_workflowstate
      - 0081_populate_workflowstate_content_type
      - 0082_alter_workflowstate_content_type_notnull
      - 0083_workflowcontenttype
    - meinberlin/apps/cms/migrations
      - 0042_upgrade_wagtail_image_related
  - .wagtail-userbar style change to web component
    - assets/scss/print.scss line 4
  - 5.0
    - New field for choosing css themes
    - wagtail/users/migrations/
      - 0012_userprofile_theme.py
  - 5.02
    - Migrate FieldPanel to TitleFieldPanel for slug field sync functionality
      - meinberlin/apps/cms/models/pages.py
- wagtail: upgrade to 5.1.x (7634)
- wagtail: upgrade to 5.2.x (7634)
- django-filters: upgrade to 23.5 as required by wagtail 5.2 (7634)

### Fixed

- captcha becomes optional depending on project settings (from a+ issues: #2449)
- deprecated warnings
  - remove default_app_config in apps
  - add a mock for session middleware get_response which cannot be none
  - replace deprecated ifequal with if tag in templates
  - replace active_phase with active_phase_ends_next in cms
- add linebreaks templatetag to bplan statement email template to display
  newlines and paragraphs properly again.
- fix contribution count on module tiles didn't include child comments (#5220)
- fixed non-standard plain text email signature delimiter to use the established
  dash dash space delimiter
- error json cannot be NULL by setting homepage empty body to {} in an earlier migration
- add custom template for pasword reset done

### Removed

- background_task_completedtask and background_task tables
- background_task app from the settings
- background_task app from the requirements
- removed kiezkasse from list on `apps/dashboard/blueprints.py`
- help text about forgot password in login form (coming from allauth)
- **BREAKING CHANGE** remove most of the project container app in preparation of
  the full deletion. **This removes all existing project containers from the
  database**. Make sure to export project container data or backup your database
  if you still need them. Only project containers are deleted, the projects they
  contain will be left untouched.
- **BREAKING CHANGE** removed `Select2MultipleWidget` and associated styling.
- apps/servicekonto: servicekonto provider

## v2308

### Changed

- update a4 to mB-v2308
- update translations
- update dependency stylelint to v15.10.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5212
- update dependency bootstrap to v5.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5122
- update dependency postcss to v8.4.27 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5215
- Revert "fix(deps): update dependency bootstrap to v5.3.1" by @philli-m in https://github.com/liqd/a4-meinberlin/pull/5219

### Fixed

- fixed inconsistent comment count
- fixed infinite comment scrolling

## v2307

### Added

- add a changelog folder and readme with guideline for new changelog system
- image and tile image alt-text field to projects, bplan, plan, container and extprojects serializers, admin and forms and display it in templates (!5121)
- add markdown rules to editorconfig
- add CategoryAndLabelAliasMixin and use in forms (#5156)
- use CategoryAliasFilter from A4 instead of CategoryFilter to allow custom labels, also get custom labels in api (#5156)
- docs: add more examples on how to test the bplan api
- add script to check in CI that a4 hashes for pip and npm match
- budgeting: added semantic time tag to react list item and updated component library
- added class and styles to ensure ratings and title can be displayed correctly on mobiles fixes #5098
- updated styling for horizontal tiles to ensure long titles work on all screens and rm uneeded classes to add to the class fixes #5097
- add class for is-read-only to support button in budgeting (!7411)
- add max height to control-bar dropdowns so users can scroll when more then 10 categories/labels (#5191)
- add template tag in list and tile project images to ensure correct alt text is served
- tests for category/label alias in budgeting api filtering, ideas list view filters and idea form
- tests for image metadata required in bplan and plan form, testing !1425
- testing tile_image_copyright, tile_image_alt_text in updated plan and project serializers, testing !1425
- test archived projects cannot be supported by testing updated rule 'meinberlin_budgeting.support_proposal'

### Changed

- in plans changed name of description_image to image to be consistent with other project types and ensure image mixin works with all models (!5121)
- reformat CHANGELOG.md
- offlineevents: only send a notification about event start if project is not a draft (#4922)
- change inheritance order to move ModelForm class from ImageRightOfUseMixin and ContactStorageConsentMixin to forms (#5156)
- budgeting: made support button inactive when proposal is archived (!5150) updated component library (!5150)
- updated captcheck js to be inline with DS improvements and move inline css to own file
- use category and label factories from a4
- allow already selected projects as possible choice for StoreFrontItem to avoid that they disappear once finished, fixes #5178
- deps: update a4 to mb-v2307
- update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/5179
- update dependency @fortawesome/fontawesome-free to v6.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5047
- update dependency acorn to v8.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5198
- update dependency autoprefixer to v10.4.14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5020
- update dependency babel-loader to v9.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5189
- update dependency black to v23.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5190
- update dependency bootstrap to v5.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5110
- update dependency css-loader to v6.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5111
- update dependency django to v3.2.20 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/5176
- update dependency django-allauth to v0.54.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5033
- update dependency django-debug-toolbar to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5072
- update dependency django-redis to v5.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5126
- update dependency eslint to v8.45.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5207
- update dependency eslint-plugin-jest to v27.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5201
- update dependency faker to v18.11.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5134
- update dependency hiredis to v2.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5055
- update dependency js-cookie to v3.0.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5078
- update dependency lint-staged to v13.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5177
- update dependency mini-css-extract-plugin to v2.7.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5080
- update dependency postcss to v8.4.26 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5202
- update dependency postcss-loader to v7.3.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5103
- update dependency psycopg2 to v2.9.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5058
- update dependency psycopg2-binary to v2.9.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5064
- update dependency pytest to v7.3.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5101
- update dependency pytest-cov to v4.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5070
- update dependency react-bootstrap-typeahead to v6.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5104
- update dependency react-router-dom to v6.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5022
- update dependency react-sticky-box to v2.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5081
- update dependency requests to v2.31.0 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/5062
- update dependency sass to v1.63.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5138
- update dependency sass-loader to v13.3.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5105
- update dependency sentry-sdk to v1.28.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5197
- update dependency stylelint to v15.10.1 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/5186
- update dependency stylelint-config-standard-scss to v9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5074
- update dependency swiper to v9.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5117
- update dependency urllib3 to v2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5088
- update dependency wagtail to v4.1.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5066
- update dependency webpack to v5.88.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5205
- update dependency webpack-cli to v5.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5102
- update dependency webpack-merge to v5.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5077
- update dependency whatwg-fetch to v3.6.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5209
- update dependency xlsxwriter to v3.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5094
- update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/5109
- update jest monorepo to v29.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5196

### Fixed

- add a missing translation for the char limit error from django-rest-framework (#4973)
- budgeting: fix control bar not shown if list is empty (#5043)
- notifications: fix typo in NotifyFollowersOnUpcomingEventEmail
- add a missing translation for the char limit error from django-rest-framework (#4973)
- fixed media query for list items aspect on larger screens, should fix #5171
- temp fix for safari not breaking word when element is within grid element (#5193)
- add missing default values to the copyright alt text partial fix for #5174
- add correct path for alt text to ensure either tile or header alt is present depending on image displayed fixes #5174
- increas max width templates/mapy_filter_and_sort: mv map switch to first line to match budgeting fixes #5170
- add styling to ensure control bar dropsdowns wrap at max width fixes #5169
- fix sass warning about negative inset variable

### Removed

- remove CategoryFactory and LabelFactory

### What's Changed

- Ks 2021 09 move poll export to a4 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3882
- fix(deps): update dependency autoprefixer to v10.3.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3885
- fix(deps): update dependency postcss to v8.3.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3886
- fix(deps): update dependency webpack to v5.54.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3887
- fix(deps): update dependency webpack to v5.55.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3888
- Ks 2021 09 update poll tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3890
- chore(deps): update dependency eslint-plugin-react to v7.26.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3892
- fix(deps): update dependency autoprefixer to v10.3.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3893
- fix(deps): update dependency postcss to v8.3.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3894
- chore(deps): update dependency lint-staged to v11.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3895
- chore(deps): update dependency markdownlint-cli to v0.29.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3898
- fix(deps): update dependency axios to v0.22.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3896
- fix(deps): update dependency webpack to v5.56.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3897
- fix(deps): update dependency bootstrap to v5.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3899
- fix(deps): update dependency webpack to v5.57.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3900
- fix(deps): update dependency mini-css-extract-plugin to v2.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3901
- chore(deps): update dependency lint-staged to v11.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3903
- fix(deps): update babel monorepo to v7.15.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3904
- fix(deps): update dependency bootstrap to v5.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3905
- fix(deps): update dependency mapbox-gl to v1.13.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3906
- fix(deps): update dependency mini-css-extract-plugin to v2.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3907
- fix(deps): update dependency react-bootstrap-typeahead to v5.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3908
- chore(deps): update dependency eslint-plugin-import to v2.25.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3911
- chore(deps): update dependency webpack-cli to v4.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3909
- fix(deps): update dependency css-loader to v6.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3910
- fix(deps): update dependency sass-loader to v12.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3914
- fix(deps): update dependency axios to v0.23.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3915
- fix(deps): update dependency webpack to v5.58.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3912
- chore(deps): update dependency eslint-plugin-import to v2.25.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3916
- chore(deps): update dependency webpack-cli to v4.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3918
- fix(deps): update dependency webpack to v5.58.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3919
- fix(deps): update dependency postcss-loader to v6.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3920
- fix(deps): update dependency webpack to v5.59.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3921
- chore(deps): update dependency eslint-plugin-promise to v5.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3923
- chore(deps): update dependency husky to v7.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3924
- chore(deps): update dependency lint-staged to v11.2.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3925
- fix(deps): update dependency babel-loader to v8.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3926
- fix(deps): update dependency mini-css-extract-plugin to v2.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3927
- fix(deps): update dependency postcss to v8.3.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3928
- chore(deps): update dependency lint-staged to v11.2.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3935
- fix(deps): update dependency style-loader to v3.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3929
- fix(deps): update dependency axios to v0.24.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3930
- fix(deps): update dependency css-loader to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3936
- fix(deps): update dependency webpack to v5.60.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3931
- chore(deps): update dependency lint-staged to v11.2.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3937
- fix(deps): update dependency sass-loader to v12.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3942
- fix(deps): update babel monorepo to v7.16.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3940
- package.json: deps downgrade mapbox-gl by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3944
- fix(deps): update dependency autoprefixer to v10.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3941
- fix(deps): update dependency webpack to v5.61.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3943
- Scheduled weekly dependency update for week 44 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3939
- fix(deps): update dependency css-loader to v6.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3947
- fix(deps): update dependency mini-css-extract-plugin to v2.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3948
- chore(deps): update dependency stylelint-declaration-strict-value to v1.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3949
- fix(deps): update dependency webpack to v5.62.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3950
- fix(deps): update dependency webpack to v5.62.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3951
- update django to 3.2 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/3945
- chore(deps): update dependency stylelint-config-standard to v23 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3934
- fix(deps): update dependency webpack to v5.63.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3952
- chore(deps): update dependency eslint to v8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3913
- [#4987]budgeting: add proposal serializer and api by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3954
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/3959
- chore(deps): update dependency stylelint to v14.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3960
- fix(deps): update dependency copy-webpack-plugin to v9.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3961
- requirements/prod: use hiredis to silence redis-py warnings by @goapunk in https://github.com/liqd/a4-meinberlin/pull/3967
- fix(deps): pin dependencies by @renovate in https://github.com/liqd/a4-meinberlin/pull/3958
- Scheduled weekly dependency update for week 46 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3957
- budgeting/proposals/list: add react list by @khamui in https://github.com/liqd/a4-meinberlin/pull/3956
- meinberlin/apps/dashboard: added new participatory budget to dashboard by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3953
- fix(deps): update dependency webpack to v5.64.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3962
- fix(deps): update babel monorepo to v7.16.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3972
- [#4987]Makefile//deps/package.json//config:add jest config setup by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3955
- dev: add option to use postgresql in dev environment by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3857
- meinberlin/apps/budgeting & dashboard: added text for third voting ph… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3974
- apps//settings: add votes app with models by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3978
- Kt 2021 11 pagination by @khamui in https://github.com/liqd/a4-meinberlin/pull/3973
- [#4987] apps/budgeting: add switch btn to BudgetingListItem as reusable compo… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3969
- apps/budgeting/proposal-list-item: adding features as moderator feedback e… by @khamui in https://github.com/liqd/a4-meinberlin/pull/3975
- [issues] Cosmetic fixes for detail and list view of proposals and ideas by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3982
- chore(deps): update dependency lint-staged to v12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3963
- [refactor] make icon switch component in react and use in toggles for project overview by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3981
- chore(deps): update dependency stylelint-config-standard to v24 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3965
- Kt 2021 proposalitem features conditions by @khamui in https://github.com/liqd/a4-meinberlin/pull/3984
- apps/votes/models//migrations: change primary key of VotingToken to i… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3987
- apps/budgeting/proposal-item: using internationalized date by @khamui in https://github.com/liqd/a4-meinberlin/pull/3986
- Scheduled weekly dependency update for week 47 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3979
- chore(deps): update babel monorepo to v7.16.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3999
- chore(deps): update dependency @testing-library/react to v12.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4000
- meinberlin/templates: added general error message on top of all forms by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3985
- Scheduled weekly dependency update for week 48 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3997
- apps/budgeting: add ordering filter to API by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4007
- meinberlin/apps/ideas and /contrib: added last edited text and date t… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4006
- meinberlin/apps/bplan: added start and enddate of plan to required fo… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3993
- fix(deps): update dependency mini-css-extract-plugin to v2.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4001
- fix(deps): update dependency postcss-loader to v6.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4002
- fix(deps): update dependency webpack to v5.64.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4003
- chore(deps): update dependency lint-staged to v12.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4004
- chore(deps): update dependency markdownlint-cli to v0.30.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4005
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4008
- fix(deps): update dependency acorn to v8.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4009
- fix(deps): update dependency postcss to v8.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4010
- apps/budgeting: readd the old list to proposal list for testing and l… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4016
- fix(deps): update dependency copy-webpack-plugin to v10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4012
- chore(deps): update dependency stylelint-config-standard-scss to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4011
- [#4987] apps/budgeting/**tests**: add snapshot for budgeting list without items by @philli-m in https://github.com/liqd/a4-meinberlin/pull/3995
- apps/documents: loading document js only in template, not globally to… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4015
- Kl 2021 11 more propsal api filters by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4014
- update psycopg2-binary to latest version by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4019
- meinberlin/apps/contrib /ideas /mapideas: added updated and created t… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4013
- Ks 2021 11 add token form to proposal list view by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4020
- assets/js: fix initialisation of blueprint-picker - fixes #4022 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4028
- apps/contrib: make sure ordering filter also works on annotated field… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/3977
- fix(deps): update dependency webpack to v5.65.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4037
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4036
- Sm 2021 12 03 inconsistent error messages issue by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4030
- [#4987] apps/contrib: add dummy count component to be used in budgetList by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4032
- apps/projects plans /contrib /ideas /mapideas /cms: added missing html_tag for… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4041
- apps/plans/templates: fix for PR #4041 syntax error by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4050
- apps/budgeting/proposal-list-item: showing modified or created date by @khamui in https://github.com/liqd/a4-meinberlin/pull/4048
- fix(deps): update dependency sass-loader to v12.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4040
- apps/maps: rm map files to a4 and update imports and deps by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4021
- Pm 2021 12 budgeting cleanup by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4052
- Sm 2021 12 08 comments missing translations issue by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4049
- Scheduled weekly dependency update for week 49 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4035
- budgeting/templates/proposal-list: only show token form for 3 phase m… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4054
- templates: blocktrans blocks refactored in all apps where these were not in 1 line by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4055
- chore(deps): update babel monorepo to v7.16.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4056
- fix(deps): update dependency postcss to v8.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4057
- apps/budgeting: add vote button component and template tag and load v… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4051
- apps/budgeting: add filter info and choices to proposal API by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4062
- translations: add missing speech mark and make po by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4061
- Kt 2021 11 proposal filter bar by @khamui in https://github.com/liqd/a4-meinberlin/pull/3994
- Kt 2021 12 js tests by @khamui in https://github.com/liqd/a4-meinberlin/pull/4053
- apps/votes: added widget to voting form by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4033
- fix(deps): update dependency copy-webpack-plugin to v10.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4058
- fix(deps): update dependency node-sass to v7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4039
- chore(deps): update dependency @testing-library/react-native to v9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4038
- Release frontend issues including poll by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4064
- apps/budgeting/api: more info in API and serializer by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4063
- Pyup scheduled update 2021 12 13 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4060
- apps/budgeting: fix list items - moderatorfeedback by @khamui in https://github.com/liqd/a4-meinberlin/pull/4073
- [#50499] restrict moderation to not change projects by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4068
- apps/budgeting/proposal-list/filters: adjusting filters to new backend info by @khamui in https://github.com/liqd/a4-meinberlin/pull/4072
- Ks 2021 12 voting api by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4067
- apps/budgeting/proposal-list-item/voting: fixing glitch with voting (… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4075
- budgeting/templatetags/react_proposals_vote: add more info to templat… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4076
- chore(deps): update dependency lint-staged to v12.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4083
- chore(deps): update dependency eslint to v8.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4084
- fix(deps): update dependency copy-webpack-plugin to v10.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4085
- apps/budgeting/proposal-item-detail/voting: making voting on detail view work by @khamui in https://github.com/liqd/a4-meinberlin/pull/4079
- settings/base.py: updated ck config to incl iframely public endpoint … by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4081
- [#5135] tests/budgeting /ideas /mapideas /projects: added missing tests for r… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4077
- apps/budgeting/filters: showing icons of every category by @khamui in https://github.com/liqd/a4-meinberlin/pull/4080
- settings/base.py: reconfig embed provider to fix #4071 by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4091
- Scheduled weekly dependency update for week 51 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4082
- chore(deps): update dependency stylelint to v14.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4093
- apps/budgeting: switch category and archived filters by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4092
- apps/budgeting/filters: make initial fetch with defaults (querystring) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4102
- Revert "settings/base.py: reconfig embed provider to fix #4071" by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4104
- Revert "settings/base.py: updated ck config to incl iframely public endpoint …" by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4105
- apps/projectcontainers/tabs: using data-bs-toggle by @khamui in https://github.com/liqd/a4-meinberlin/pull/4108
- apps/budgeting/js-tests: FilterBar.jsx and FilterBarDropdown.jsx by @khamui in https://github.com/liqd/a4-meinberlin/pull/4088
- apps/budgeting/proposal-list-item/badges: adding point_label propoert… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4113
- [#5049] Kl 2021 12 restrict moderators by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4111
- Ks 2021 12 token voting permissions by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4106
- Pm 2021 12 styling issues jan milestone by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4112
- chore(deps): update dependency lint-staged to v12.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4116
- fix(deps): update dependency node-sass to v7.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4117
- chore(deps): update dependency eslint-plugin-react to v7.28.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4118
- fix(deps): update dependency acorn to v8.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4119
- assets/buttons: adding better focus behaviour for button light //list… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4120
- Ks 2021 12 votes tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4123
- budgeting/assets/VoteButton: add tabindex so vote is tabable by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4122
- Scheduled weekly dependency update for week 52 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4115
- deps: update and tag a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4125
- [#5042] release translations by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4126
- chore(deps): update babel monorepo to v7.16.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4128
- chore(deps): update dependency lint-staged to v12.1.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4129
- fix(deps): pin dependencies by @renovate in https://github.com/liqd/a4-meinberlin/pull/3998
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4131
- Scheduled weekly dependency update for week 01 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4127
- fix(deps): update dependency autoprefixer to v10.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4130
- base.py: add variable to assign embed_provider url via admin by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4132
- tests/budgeting: test proposals api and serializer by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4133
- tests/documents/rules /offlineevents/rules /plans/rules: group member… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4110
- [#4126 (comment)] apps/budgeting: consolidate wording proposal list by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4136
- [#5051(part 1] Installing async comments and styling by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4066
- deps/py: update Django to 3.2.11 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4138
- Ks 2022 01 store token in session by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4134
- apps/plans: fix plan list translations by moving strings to variables in PlansList.jsx by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4140
- Ks 2022 01 plans detail tiny fix by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4141
- apps/livequestions apps/plans: fixed missing translations by moving translation strings into variables at top of files in all affected jsx files by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4151
- chore(deps): update babel monorepo to v7.16.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4143
- chore(deps): update dependency lint-staged to v12.1.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4144
- fix(deps): update dependency autoprefixer to v10.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4145
- fix(deps): update dependency jest to v27.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4146
- fix(deps): update dependency mapbox-gl to v1.13.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4147
- fix(deps): update dependency mini-css-extract-plugin to v2.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4148
- chore(deps): update dependency eslint to v8.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4156
- fix(deps): update dependency mini-css-extract-plugin to v2.5.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4157
- fix(deps): update dependency webpack to v5.66.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4158
- fix(deps): update dependency axios to v0.25.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4159
- chore(deps): update dependency lint-staged to v12.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4160
- django-admin: fix custom CK editor fields by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4168
- Move translations in JSX-Files to variables by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4172
- Scheduled weekly dependency update for week 05 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4173
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4162
- chore(deps): update dependency webpack-cli to v4.9.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4163
- fix(deps): update dependency copy-webpack-plugin to v10.2.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4164
- fix(deps): update dependency mini-css-extract-plugin to v2.5.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4169
- fix(deps): update dependency postcss to v8.4.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4175
- chore(deps): update dependency eslint to v8.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4174
- apps/plans: change participation choices and adapt old plans by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4186
- Ks 2022 02 participation filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4189
- apps/plans/forms//modal//plan_form: add form field to modal, adapt in… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4184
- documentation: adding howto testing emails in mB by @khamui in https://github.com/liqd/a4-meinberlin/pull/4191
- [#5404] apps/organisations: make organisation slugs editable in django-form by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4188
- [#5404] apps/projects: show editable project slug field in django-form by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4192
- ci: upgrade container to ubuntu 20.04 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4193
- Scheduled weekly dependency update for week 08 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4190
- apps/plans: add participation field info to plan detail by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4195
- tests/users: add testing of initator rights in other organisations by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4196
- comment styling to match design by @khamui in https://github.com/liqd/a4-meinberlin/pull/4185
- config: set ckeditor provider from local.py by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4182
- chore(deps): update dependency eslint-plugin-promise to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4086
- chore(deps): update dependency lint-staged to v12.3.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4165
- chore(deps): update dependency stylelint to v14.5.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4166
- fix(deps): update dependency webpack to v5.69.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4167
- fix(deps): update dependency jest to v27.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4180
- plans/FilterRadio//FilterSecondary: refactor to ensure keyboard acces… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4194
- fix(deps): update dependency css-loader to v6.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4179
- chore(deps): update dependency markdownlint-cli to v0.31.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4178
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4177
- fix(deps): update dependency @fortawesome/fontawesome-free to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4181
- tests/projects/rules: added test to show initiator vs group member rights by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4203
- Ks 2022 02 csrf failure template by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4202
- Ks 2022 02 csrf failure template 2 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4204
- [5378] appd/embed: remove embed code from project and linkage basic dashboar… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4205
- Kl 2022 02 translations by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4206
- deps/js: remove axios by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4209
- deps: update a4 - for new comment date format by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4210
- Pm 2022 02 filter a11y tweaks by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4201
- chore(deps): update dependency @testing-library/react to v12.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4212
- fix(deps): update dependency postcss to v8.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4213
- fix(deps): update dependency react-bootstrap-typeahead to v5.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4214
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4215
- fix(deps): update dependency sass-loader to v12.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4216
- Pm 2022 03 issues a11y by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4223
- apps/bplan/tasks: fix UnicodeDecodeError to return None to be handled… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4228
- Pm 2022 03 issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4234
- Scheduled weekly dependency update for week 09 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4211
- chore(deps): update dependency stylelint-config-standard to v25 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4219
- chore(deps): update actions/setup-python action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4218
- chore(deps): update actions/checkout action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4224
- chore(deps): update actions/setup-node action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4217
- chore(deps): update dependency eslint-plugin-react to v7.29.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4238
- fix(deps): update dependency postcss to v8.4.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4240
- chore(deps): update dependency lint-staged to v12.3.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4239
- fix(deps): update dependency css-loader to v6.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4241
- fix(deps): update dependency webpack to v5.70.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4243
- fix(deps): update dependency css-loader to v6.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4245
- apps/plans & apps/plans/templates: default text for participation explanation by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4233
- Ks 2022 03 use project admin form from a4 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4236
- Scheduled weekly dependency update for week 10 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4237
- Pm 2022 03 issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4246
- Revert "fix(deps): update dependency @fortawesome/fontawesome-free to v6" by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4247
- Kl 2022 03 update a4 translate by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4248
- comments_async/date: break date into new line by @khamui in https://github.com/liqd/a4-meinberlin/pull/4231
- Pm 2022 03 milestone issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4249
- fix(deps): update dependency mini-css-extract-plugin to v2.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4242
- comments_async/filter/search: clear button fixes #4255 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4259
- apps/plans & adhocracy4/comments_async: wording issues by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4258
- style glitches bugfix4252 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4260
- debs: update a4 for comment issues by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4261
- apps/notifications: take absolute url of comment, not item commented on by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4262
- [#5629] meinberlin/templates: updated header to latest berlin.de version by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4264
- modul/vorhaben/level-of-participation: styles fix infobox on vorhaben… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4265
- chore(deps): update babel monorepo to v7.17.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4268
- chore(deps): update dependency @testing-library/react to v12.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4269
- plan/detail/translations: fixing read less and make translations by @khamui in https://github.com/liqd/a4-meinberlin/pull/4271
- Scheduled weekly dependency update for week 11 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4267
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4270
- deps/github: use https to clone a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4272
- fix(deps): update dependency autoprefixer to v10.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4273
- fix(deps): update dependency postcss to v8.4.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4274
- debs: update a4 for comments in poll issue by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4278
- assets/a4-comments: add margin to top for templates with no bottom ma… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4279
- deps: use tagged a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4280
- Revert "fix(deps): update dependency mapbox-gl to v1.13.2" by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4282
- chore(deps): update dependency @babel/core to v7.17.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4284
- chore(deps): update dependency lint-staged to v12.3.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4285
- fix(deps): update dependency autoprefixer to v10.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4286
- deps: excluding mapbox from being updated by renovate by @khamui in https://github.com/liqd/a4-meinberlin/pull/4291
- deps: excluding mapbox from being updated by renovate by @khamui in https://github.com/liqd/a4-meinberlin/pull/4292
- fix(deps): update dependency postcss to v8.4.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4287
- chore(deps): update dependency stylelint to v14.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4288
- account: add password reset unknown email email template, add setting… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4293
- account: unknown account mail wording update by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4294
- meinberlin/apps/contrib: add missing account messages translations by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4296
- config: remove captcha_url by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4297
- tests: add missing CAPTCHA_URL by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4304
- chore(deps): update dependency stylelint to v14.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4299
- fix(deps): update dependency babel-loader to v8.2.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4300
- chore(deps): update dependency @testing-library/react-native to v9.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4301
- chore(deps): update dependency eslint to v8.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4302
- fix(deps): update dependency moment to v2.29.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4306
- fix(deps): update dependency webpack to v5.71.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4307
- chore(deps): update dependency eslint-plugin-import to v2.26.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4309
- chore(deps): update dependency @testing-library/react to v12.1.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4311
- chore(deps): update babel monorepo to v7.17.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4310
- chore(deps): update dependency eslint to v8.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4312
- fix(deps): update dependency webpack to v5.72.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4313
- Scheduled weekly dependency update for week 16 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4314
- fix(deps): update dependency moment to v2.29.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4316
- tests/newsletter: check that not choosing project does give an error … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4321
- apps/notifications: remove unused template tag by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4320
- chore(deps): update dependency lint-staged to v12.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4315
- chore(deps): update dependency stylelint to v14.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4317
- fix(deps): update dependency leaflet to v1.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4318
- apps/newsletters: make clean more robust by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4322
- fix(deps): update dependency autoprefixer to v10.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4324
- fix(deps): update dependency babel-loader to v8.2.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4325
- fix(deps): update dependency acorn to v8.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4328
- chore(deps): update dependency @testing-library/react-native to v9.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4330
- chore(deps): update dependency lint-staged to v12.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4331
- chore(deps): update dependency eslint to v8.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4326
- chore(deps): update dependency stylelint to v14.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4332
- chore(deps): update babel monorepo to v7.17.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4334
- chore(deps): update dependency stylelint to v14.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4335
- fix(deps): update dependency autoprefixer to v10.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4336
- fix(deps): update dependency postcss to v8.4.13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4337
- chore(deps): update dependency stylelint to v14.8.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4339
- chore(deps): update dependency eslint to v8.15.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4340
- fix(deps): update dependency webpack to v5.72.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4343
- chore(deps): update babel monorepo to v7.17.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4345
- chore(deps): update dependency stylelint to v14.8.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4348
- fix(deps): update dependency postcss to v8.4.14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4349
- chore(deps): update babel monorepo to v7.18.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4350
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4351
- chore(deps): update dependency lint-staged to v12.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4352
- chore(deps): update dependency stylelint to v14.8.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4353
- captcheck.js: fix typo for switch aria-label by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4355
- [5929] apps/plans: add explanation to export by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4363
- apps/bplan: do not use filename from url, make one - fixes #4356 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4364
- deps: use own version of django-autoslug with fix - fixes #4366 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4367
- settings/renovate: enable updating py packages by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4380
- fix(deps): update dependency moment to v2.29.4 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4382
- chore(deps): update dependency django to v3.2.15 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4381
- remove testing-library/react-native by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4387
- fix(deps): update dependency react-sticky-box to v1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4244
- update most dependencies to react 18 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4388
- chore(deps): update actions/cache action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4289
- chore(deps): update dependency husky to v8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4341
- fix(deps): update dependency copy-webpack-plugin to v11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4346
- chore(deps): update dependency django-cloudflare-push to v0.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4390
- fix(deps): update dependency postcss-loader to v7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4354
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4386
- fix(deps): update dependency autoprefixer to v10.4.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4395
- fix(deps): update dependency jquery to v3.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4396
- chore(deps): update dependency pytest to v7.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4393
- chore(deps): update dependency freezegun to v1.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4392
- chore(deps): update dependency python-magic to v0.4.27 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4394
- chore(deps): update dependency django-allauth to v0.51.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4399
- chore(deps): update dependency bcrypt to v3.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4389
- chore(deps): update dependency easy-thumbnails to v2.8.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4391
- chore(deps): update dependency django-ckeditor to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4401
- chore(deps): update dependency django-debug-toolbar to v3.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4402
- chore(deps): update dependency pytest-factoryboy to v2.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4404
- chore(deps): update dependency flake8 to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4411
- chore(deps): update dependency faker to v14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4410
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4409
- makefile: make relase and install with npm legacy-peer-deps by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4413
- chore(deps): update dependency sentry-sdk to v1.9.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4406
- chore(deps): update dependency whitenoise to v6.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4408
- chore(deps): update dependency lint-staged to v13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4415
- chore(deps): update dependency requests to v2.28.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4405
- chore(deps): update dependency pytest to v7.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4416
- chore(deps): update dependency bcrypt to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4417
- chore(deps): update dependency django-enumfield to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4419
- fix(deps): update dependency sass-loader to v13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4424
- chore(deps): update dependency stylelint-config-standard to v28 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4422
- fix(deps): update dependency postcss to v8.4.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4398
- chore(deps): update actions/setup-python action to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4431
- chore(deps): update dependency stylelint to v14.11.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4407
- fix(deps): update dependency mini-css-extract-plugin to v2.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4397
- chore(deps): update dependency markdownlint-cli to v0.32.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4414
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4427
- chore(deps): update dependency webpack-cli to v4.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4428
- fix(deps): update dependency acorn to v8.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4421
- fix(deps): update dependency bootstrap to v5.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4429
- fix(deps): update dependency webpack to v5.74.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4430
- chore(deps): update dependency eslint-plugin-react to v7.31.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4434
- chore(deps): update dependency eslint-plugin-react to v7.31.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4435
- chore(deps): update dependency eslint-plugin-react to v7.31.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4436
- chore(deps): update dependency @testing-library/react to v13.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4308
- settings: remove travis config by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4400
- Kl 2022 09 update a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4426
- fix(deps): update dependency react-bootstrap-typeahead to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4437
- chore(deps): update dependency stylelint-config-standard-scss to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4423
- chore(deps): update dependency eslint-plugin-react to v7.31.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4441
- chore(deps): update babel monorepo to v7.19.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4442
- chore(deps): update dependency wagtail to v2.16.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4440
- chore(deps): update dependency sentry-sdk to v1.9.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4439
- update jest to v29 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4443
- Pm 2022 09 rm planifolia by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4438
- fix(deps): update dependency bootstrap to v5.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4453
- fix(deps): update dependency node-sass to v7.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4454
- assets/\*: additional design fixes due to moving to bs by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4455
- replace node-sass with sass by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4458
- [#6422] django lists: templates/pagination.html: update pagination template by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4451
- package.json//webpack: rm mapbox and replace with maplibre by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4459
- Ks 2022 09 add module types by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4449
- ci: remove frontend coverage app by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4457
- [5044] Kl 2022 09 dashboard token export by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4444
- chore(deps): update dependency eslint-plugin-react to v7.31.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4463
- chore(deps): update jest monorepo to v29.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4465
- fix(deps): update dependency autoprefixer to v10.4.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4466
- chore(deps): update dependency eslint to v8.23.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4467
- Ks 2022 09 module type fixes by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4464
- [5044] apps/votes: add token generation component to dashboard, use async tasks by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4468
- [6421] apps/notifications: send email on moderator feedback to proposal cont… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4469
- fix(deps): update dependency autoprefixer to v10.4.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4472
- Ks 2022 09 proposal form display by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4473
- tests: test dashboard components by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4471
- chore(deps): update babel monorepo to v7.19.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4478
- fix(deps): update dependency autoprefixer to v10.4.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4479
- budgeting/pagination.html: disable threedots buttons by @khamui in https://github.com/liqd/a4-meinberlin/pull/4476
- Pm 2022 09 pagination js basic by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4461
- Ks 2022 09 proposals random sorting by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4475
- chore(deps): update dependency stylelint to v14.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4481
- [6421] apps/budgeting: only sent moderated email to contact saved in form, n… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4482
- [5044 & 6487] dashboard token validation by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4477
- fix(deps): update dependency autoprefixer to v10.4.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4491
- Kl 2022 09 dashboard token perms by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4484
- chore(deps): update dependency stylelint to v14.12.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4492
- fix(deps): update dependency sass to v1.55.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4497
- chore(deps): update dependency django-ckeditor to v6.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4450
- Ks 2022 09 budgeting search filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4496
- add isort config by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4495
- fix deprecated sass functions by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4499
- chore(deps): update dependency eslint-plugin-n to v15.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4498
- webpack: only export a4 into this by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4503
- chore(deps): update dependency eslint to v8.24.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4509
- [#6460]apps/_/assets/_: update render function syntax| deps: update a4 hash t… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4489
- [#6519] Ks 2022 09 budgeting label filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4508
- Kl 2022 09 undo pagination change by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4520
- budgeting/test_propsal_api: test search filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4505
- [#6486] budgeting-list/tiles: adding reference number to tile by @khamui in https://github.com/liqd/a4-meinberlin/pull/4493
- [#6486]budgeting-list/filterbar/search: adding freetext search components by @khamui in https://github.com/liqd/a4-meinberlin/pull/4480
- chore(deps): update dependency faker to v15 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4519
- chore(deps): update dependency django-debug-toolbar to v3.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4512
- chore(deps): update dependency sentry-sdk to v1.9.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4518
- chore(deps): update babel monorepo to v7.19.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4527
- tests/budgeting: test labels filter and labels in serializer by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4524
- [#6425] lighthouse fix for token input by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4526
- apps/votes: change wording, order and slug for voting code dashboard … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4517
- chore(deps): update dependency stylelint to v14.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4528
- chore(deps): update jest monorepo to v29.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4529
- [updates] fixes from style lib removal by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4516
- chore(deps): update dependency pytest-cov to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4531
- chore(deps): update dependency djangorestframework to v3.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4500
- fix(deps): update dependency leaflet to v1.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4501
- [#6422] pagination issues fixes by @khamui in https://github.com/liqd/a4-meinberlin/pull/4513
- Jd 2022 9 revert leaflet by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4533
- [#6486] filter jstests by @khamui in https://github.com/liqd/a4-meinberlin/pull/4530
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4384
- chore(deps): update jest monorepo to v29.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4535
- fix(deps): update dependency postcss to v8.4.17 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4536
- tests: modify django mock by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4541
- chore(deps): update dependency django to v3.2.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4539
- chore(deps): update dependency sentry-sdk to v1.9.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4538
- fix(deps): update dependency leaflet to v1.9.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4543
- jstests: test conditional rendering of filters after click by @khamui in https://github.com/liqd/a4-meinberlin/pull/4540
- [updates] js syntax updating by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4532
- fix(deps): update dependency bootstrap to v5.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4537
- control-bar/filter: fixing behavior & fix spacing (styling) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4534
- fix header image size in plans by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4546
- fix(deps): update dependency sass-loader to v13.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4549
- chore(deps): update dependency eslint to v8.25.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4554
- chore(deps): update dependency eslint-plugin-react to v7.31.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4556
- chore(deps): update dependency @babel/preset-env to v7.19.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4557
- chore(deps): update dependency eslint-plugin-react to v7.31.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4558
- fix(deps): update dependency postcss to v8.4.18 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4560
- chore(deps): update dependency eslint-plugin-promise to v6.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4561
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4563
- [#6519] label on tiles by @khamui in https://github.com/liqd/a4-meinberlin/pull/4542
- assets/dropdown: update focus colour and update aria label, rm pointl… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4562
- chore(deps): update dependency faker to v15.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4559
- chore(deps): update dependency bcrypt to v4.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4555
- chore(deps): update dependency psycopg2-binary to v2.9.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4548
- chore(deps): update jest monorepo to v29.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4564
- chore(deps): update dependency stylelint to v14.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4566
- apps/votes: add more info to task by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4490
- chore(deps): update dependency stylelint-config-standard to v29 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4567
- CategorySelect: manually trigger select2() by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4544
- don't use precompiled psycopg2 for prod by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4571
- Ks 2022 09 support phase by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4545
- chore(deps): update jest monorepo to v29.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4578
- [6536] Kl 2022 10 label filter by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4572
- chore(deps): update dependency eslint-plugin-promise to v6.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4586
- budgeting/map/switchbutton: fix #4523 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4576
- chore(deps): update babel monorepo to v7.19.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4587
- budgeting-list-item/styles: having a label\_\_link class to position th… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4591
- fix(deps): update dependency @fortawesome/fontawesome-free to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4456
- budgeting//contrib/filters: add random ordering to ProposalFilterSet … by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4582
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4579
- apps/item detail templates: use label/badges from model property and … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4585
- filters via router by @khamui in https://github.com/liqd/a4-meinberlin/pull/4573
- chore(deps): update dependency sentry-sdk to v1.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4593
- chore(deps): update dependency eslint to v8.26.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4604
- chore(deps): update dependency sentry-sdk to v1.10.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4603
- budgeting/filter/dropdown: align selectable options left fixes #4598 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4607
- [#6593] deps: wagtail3 update by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4583
- fix(deps): update dependency acorn to v8.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4610
- chore(deps): update jest monorepo to v29.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4613
- [6560] apps/moderator feedback: add new choice and filter to budgeting react list by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4602
- chore(deps): update dependency wagtail to v3.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4612
- assets/poll: remove popper styling and package and update poll styling by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4577
- [#6593] deps: wagtail4 update by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4615
- chore(deps): update dependency psycopg2 to v2.9.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4619
- chore(deps): update dependency psycopg2-binary to v2.9.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4620
- chore(deps): update dependency pytest to v7.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4617
- voting: fix some spelling issues by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4592
- renovate: wagtail < 4.2 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4618
- [6560] [6536] add tests by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4623
- budgeting: add rule to view support also between phases and use rule … by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4606
- fixes #4595 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4627
- Pm 2022 10 styling issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4609
- renovate: use < for allwed versions by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4629
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4625
- chore(deps): update dependency stylelint-config-standard-scss to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4614
- fix(deps): update dependency autoprefixer to v10.4.13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4635
- chore(deps): update dependency eslint-plugin-n to v15.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4637
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4643
- fix(deps): update dependency react-router-dom to v6.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4639
- fix(deps): update dependency babel-loader to v8.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4645
- chore(deps): update dependency stylelint to v14.14.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4647
- fix(deps): update dependency sass to v1.56.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4648
- [6609 ]Ks 2022 10 support btw phases by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4638
- chore(deps): update dependency stylelint-config-standard-scss to v6.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4649
- chore(deps): update dependency eslint-plugin-jest to v27.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4651
- chore(deps): update babel monorepo to v7.20.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4652
- chore(deps): update jest monorepo to v29.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4662
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4653
- chore(deps): update dependency husky to v8.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4663
- Ks 2022 11 support phase tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4655
- chore(deps): update jest monorepo to v29.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4665
- fix(deps): update dependency sass to v1.56.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4666
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4650
- chore(deps): update dependency faker to v15.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4640
- chore(deps): update dependency eslint-plugin-n to v15.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4668
- fix(deps): update dependency webpack to v5.75.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4669
- fix(deps): update dependency sass-loader to v13.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4671
- tests/budgeting: test templatetags by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4670
- chore(deps): update dependency eslint-plugin-jest to v27.1.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4675
- [issues]livequestions/categorySelect: remove select2 fix, styling off but fun… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4636
- chore(deps): update dependency django-filter to v22 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4420
- Ks 2022 11 ampel wording changes by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4679
- fix(deps): update dependency postcss to v8.4.19 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4676
- chore(deps): update dependency stylelint to v14.15.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4680
- Pm 2022 10 a11y errors by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4633
- fix(deps): update dependency babel-loader to v9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4634
- fix(deps): update dependency css-loader to v6.7.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4681
- [technical] budgeting/assests/\*, PlansList: update linting rules and jsx files by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4672
- [issues] filter_bar, switch: update styling to filter buttons fixes #4608 by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4673
- fix labels helptext by @khamui in https://github.com/liqd/a4-meinberlin/pull/4632
- chore(deps): update dependency wagtail to v4.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4621
- Ks 2022 11 add moderator tasks by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4682
- templates/form_fields: add widget_tweaks template tags to use add_err… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4687
- chore(deps): update dependency faker to v15.3.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4685
- chore(deps): update dependency sentry-sdk to v1.11.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4690
- fix(deps): update dependency @fortawesome/fontawesome-free to v6.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4691
- notifications/notify_contact_on_moderator_feedback: change wording as… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4693
- fix(deps): update dependency mini-css-extract-plugin to v2.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4694
- apps/votes/views: use gettext_lazy instead of gettext to fix tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4689
- Ks 2022 11 moderation tasks filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4696
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4700
- tests/budgeting: test moderation task filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4699
- livequestions/CatergorySelect//Filters//QuestionForm: only render cat… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4705
- [6668] display mod things in proposal detail and form by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4688
- [Issues] Pm 2022 11 issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4706
- chore(deps): update dependency zeep to v4.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4702
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4692
- fix(deps): update dependency bootstrap to v5.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4708
- fix(deps): update dependency leaflet to v1.9.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4701
- Kl 2022 11 moderator emails by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4704
- [issues] Pm 2022 11 issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4711
- Ks 2022 11 mod task ordering by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4713
- chore(deps): update dependency sentry-sdk to v1.11.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4710
- chore(deps): update dependency faker to v15.3.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4712
- chore(deps): update dependency webpack-cli to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4695
- Pm 2022 11 semantic html by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4709
- [6668] apps/budgeting/moderation: wording changes by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4715
- apps/polls: remove old migrations by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4716
- [issues] toggle filters btn behavior by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4683
- chore(deps): update dependency flake8 to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4718
- chore(deps): update dependency eslint-plugin-jest to v27.1.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4723
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4724
- add tests for group member perms by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4707
- chore(deps): update dependency lint-staged to v13.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4726
- chore(deps): update dependency @babel/core to v7.20.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4729
- [6668] moderator view tests and comp lib by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4725
- moderationtasks/dashboard: fix show mod tasks in pb 1 phase, fixes #4727 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4730
- fix(deps): update dependency mini-css-extract-plugin to v2.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4732
- fix(deps): update dependency postcss-loader to v7.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4733
- assets/details: hide the default arrow on safari fixes #4720 by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4731
- fix(deps): update dependency react-router-dom to v6.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4735
- chore(deps): update dependency eslint to v8.29.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4739
- chore(deps): update dependency stylelint to v14.16.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4740
- chore(deps): update dependency lint-staged to v13.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4742
- chore(deps): update dependency eslint-plugin-n to v15.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4743
- chore(deps): update dependency webpack-cli to v5.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4744
- fix(deps): update dependency mini-css-extract-plugin to v2.7.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4745
- fix(deps): update dependency react-router-dom to v6.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4747
- fix(deps): update dependency sass to v1.56.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4750
- fix(deps): update dependency postcss to v8.4.20 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4751
- a4/dashboard/sidebar/DocumentManagement.jsx: update dashboard by @khamui in https://github.com/liqd/a4-meinberlin/pull/4748
- deps: adding missing deps from a4 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4749
- [issues/updates] small fixes still from planifolia rm by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4752
- Pm 2022 12 a4 deps by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4753
- chore(deps): update dependency django-debug-toolbar to v3.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4741
- chore(deps): update dependency pytest-factoryboy to v2.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4737
- chore(deps): update dependency faker to v15.3.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4734
- assets/list_item: update max width fixes #4657 by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4756
- chore(deps): update dependency isort to v5.11.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4755
- deps: tag and update a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4762
- fix(deps): update dependency css-loader to v6.7.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4769
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4771
- [issues] stage/prod release issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4772
- chore(deps): update dependency eslint-plugin-jest to v27.1.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4775
- fix(deps): update dependency react-router-dom to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4776
- chore(deps): update dependency eslint to v8.30.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4777
- fix(deps): update dependency sass to v1.57.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4778
- [6799] budegting proposal back button by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4773
- fix(deps): update dependency maplibre-gl to v2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4462
- fix(deps): update dependency sass to v1.57.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4781
- chore(deps): update dependency isort to v5.11.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4760
- chore(deps): update dependency easy-thumbnails to v2.8.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4780
- fix(deps): update dependency react-router-dom to v6.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4783
- chore(deps): update dependency isort to v5.11.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4784
- chore(deps): update dependency sentry-sdk to v1.12.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4774
- chore(deps): update babel monorepo to v7.20.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4786
- [6799] tests/budgeting: add tests for back link in detail view by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4785
- fix(deps): update dependency react-router-dom to v6.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4787
- chore(deps): update dependency @babel/plugin-transform-modules-commonjs to v7.20.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4788
- do not explicitly install py requirements only used in a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4790
- deps/python: use moved autoslug repo by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4789
- [#6667] swiper phases by @khamui in https://github.com/liqd/a4-meinberlin/pull/4759
- apps/budgeting: add anchor link and use in list by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4782
- [6876] py packages by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4791
- chore(deps): update dependency stylelint to v14.16.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4793
- replace trans -> translate by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4796
- chore(deps): update dependency django-allauth to v0.52.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4794
- chore(deps): update dependency xlsxwriter to v3.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4792
- chore(deps): update dependency hiredis to v2.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4766
- fix(deps): update dependency jquery to v3.6.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4757
- deps: update leaflet.Markercluster by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4797
- chore(deps): update dependency eslint to v8.31.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4798
- chore(deps): update dependency eslint-plugin-jest to v27.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4800
- fix(deps): update dependency @maplibre/maplibre-gl-leaflet to v0.0.19 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4802
- chore(deps): update dependency husky to v8.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4803
- chore(deps): update dependency xlsxwriter to v3.0.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4799
- [#6908] remove bcrypt and old a2 password hasher by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4808
- chore(deps): update dependency @babel/core to v7.20.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4811
- fix(deps): update dependency babel-loader to v9.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4812
- chore(deps): update dependency xlsxwriter to v3.0.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4813
- js-packages: remove momentjs by @khamui in https://github.com/liqd/a4-meinberlin/pull/4806
- chore(deps): update dependency whitenoise to v6.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4804
- translations: getting latest translations on webplate by @khamui in https://github.com/liqd/a4-meinberlin/pull/4817
- chore(deps): update dependency eslint-plugin-jest to v27.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4821
- fix(deps): update dependency postcss to v8.4.21 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4822
- chore(deps): update dependency markdownlint-cli to v0.33.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4823
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4820
- remove pollyfills for fetch and promise by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4795
- fix(deps): update dependency react-router-dom to v6.6.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4826
- chore(deps): update dependency eslint-plugin-jsx-a11y to v6.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4828
- [6876] remove django-capture-tag by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4805
- webpack: fix order of imports, remove unused css by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4831
- chore(deps): update dependency hiredis to v2.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4830
- chore(deps): update dependency faker to v16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4827
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4833
- chore(deps): update dependency easy-thumbnails to v2.8.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4825
- apps/\* map containing/zoom-buttons: adding role and aria-label by @khamui in https://github.com/liqd/a4-meinberlin/pull/4835
- [6669] apps/moderatorfeedback: change wording by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4819
- [issues] styling release issues by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4834
- [6876] js packages by @khamui in https://github.com/liqd/a4-meinberlin/pull/4801
- chore(deps): update dependency babel-loader to v9.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4837
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4836
- [issues] notificatio issue and rating unifying by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4838
- [6669] apps/contrib/item-detail: restyle moderator feedback, move status dis… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4818
- chore(deps): update dependency requests to v2.28.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4840
- chore(deps): update dependency faker to v16.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4842
- rename moderatorfeedback by @khamui in https://github.com/liqd/a4-meinberlin/pull/4839
- Ks 2023 01 add black by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4843
- chore(deps): update dependency sentry-sdk to v1.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4841
- chore(deps): update dependency eslint to v8.32.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4846
- [6401] apps/votes: add own votes filter to budgeting list and only show during phase by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4847
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4848
- fix(deps): update dependency swiper to v8.4.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4849
- Jd 2023 01 make translations by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4856
- fix(deps): update dependency react-router-dom to v6.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4861
- apps/notifications: show moderator status in email by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4860
- fix(deps): update dependency acorn to v8.8.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4869
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4858
- Ks 2023 01 filter issues by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4865
- chore(deps): update jest monorepo to v29.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4870
- Ks 2023 01 several tokens in session by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4872
- [issues] Poll styling issues and dep updates by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4859
- README: update installation instruction by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4874
- chore(deps): update dependency sentry-sdk to v1.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4868
- chore(deps): update jest monorepo to v29.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4875
- fix(deps): update dependency react-router-dom to v6.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4877
- tests/budgeting//votes: test storing several tokens in session by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4876
- chore(deps): update dependency eslint to v8.33.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4881
- chore(deps): update dependency eslint-plugin-react to v7.32.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4882
- [6958] apps/budgeting: display map or list as back link text depending on mo… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4879
- fix(deps): update dependency swiper to v8.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4883
- chore(deps): update dependency xlsxwriter to v3.0.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4844
- chore(deps): update dependency faker to v16.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4854
- chore(deps): update dependency isort to v5.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4880
- chore(deps): update dependency pytest to v7.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4845
- [4810]apps/budgeting/controlbar: fix horizontal spacing of filter dro… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4884
- Jd 2023 01 no obsolete translations by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4886
- [6963] VotingToken: use and store hashes instead of codes by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4866
- fix(deps): update dependency sass to v1.58.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4889
- Revert "[6963] VotingToken: use and store hashes instead of codes" by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4892
- budgeting: prevent auto-filling of voting token by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4888
- [#4664]apps/budgeting/SupportBox: Accessibility "Support-Button" (Voi… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4863
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4894
- Ks 2023 03 annotate vote count by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4896
- [6951] apps/budgeting: end session on button click by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4878
- chore(deps): update dependency django to v3.2.17 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4893
- [#6402] apps/budgeting: add vote count to serializer and tile and detail view by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4862
- Jd 2023 01 store codes as hash by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4901
- [7008]apps/budgeting/vote-button: only show vote button if has sessio… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4885
- [#6951]scss/modal: styling modal to match design (depending on a4) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4871
- budgeting/templates/proposal_list: keep url params when token is ente… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4906
- Jd 2023 01 rename accordion by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4902
- Jd 2023 01 fixtures by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4873
- [#6462] add vote to map popups a4 dep by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4903
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4908
- translations: new strings by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4909
- fix(deps): update dependency react-router-dom to v6.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4918
- [4904]apps/ideas & mapideas/dashboard: export as excel missing for bo… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4915
- [6958] apps/budgeting: display "map" as default back-link text, apps/proriza… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4910
- dep: update a4 to apply poll results fix by @khamui in https://github.com/liqd/a4-meinberlin/pull/4919
- chore(deps): update dependency black to v23 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4890
- chore(deps): update dependency xlsxwriter to v3.0.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4905
- chore(deps): update dependency wagtail to v4.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4914
- chore(deps): update dependency sentry-sdk to v1.15.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4923
- chore(deps): update dependency lint-staged to v13.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4921
- [4907]apps/votes: helptext and package size set to 1 mio, instead of … by @khamui in https://github.com/liqd/a4-meinberlin/pull/4916
- [4912]templates/a4dashboard/progress: fix wrong "depublish" by @khamui in https://github.com/liqd/a4-meinberlin/pull/4925
- [4809]modules/detail/phases: fixing line-break and colors of phase st… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4928
- [6669]apps/budgeting/moderator-feedback: detail-info title fontsize s… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4929
- fix(deps): update dependency @fortawesome/fontawesome-free to v6.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4933
- chore(deps): update jest monorepo to v29.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4931
- apps/votes: decrease numbers for token generation batches, download p… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4934
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4935
- chore(deps): update dependency faker to v16.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4932
- [#7008 #6402 tests] list view fixes and tests by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4927
- apps/ideas/views: add all missing annotations in AbstractIdeaListView by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4937
- apps/votes: increase token batch sizes again, batch update the tokens… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4936
- apps/votes: change migration to delete and recreate tables by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4938
- apps/votes/tasks//views: decrease BATCH_SIZE, PACKAGE_SIZE, TOKENS_PE… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4943
- [4853]apps/budgeting/list-item/labels: char limit for ampel labels re… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4941
- chore(deps): update dependency faker to v16.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4944
- budeting/assets/BudgetingProposalList: add space by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4947
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4948
- apps/cms: use model fields for storefront counts by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4940
- Kl 2023 02 update and tag a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4949
- chore(deps): update dependency eslint to v8.34.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4950
- budgeting/proposal_list: add class so add token button not huge by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4930
- tests/account//votes: testing story #6951, test that tokens are delet… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4926
- notifications/notify_creator_on_moderator_feedback: add left align st… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4954
- chore(deps): update dependency lint-staged to v13.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4957
- fix(deps): update dependency sass to v1.58.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4959
- chore(deps): update dependency faker to v17 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4960
- fix(deps): update dependency swiper to v9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4891
- fix(deps): update dependency react-sticky-box to v2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4917
- chore(deps): update jest monorepo to v29.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4964
- chore(deps): update dependency django to v3.2.18 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4967
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4970
- fix(deps): update dependency sass to v1.58.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4972
- chore(deps): update dependency @testing-library/react to v14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4971
- add debug log for bplan api by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4968
- fix(deps): update dependency react-markdown to v8.0.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4855
- [4920]account/email: adding template for account already exists case … by @khamui in https://github.com/liqd/a4-meinberlin/pull/4956
- [6562]apps/plans/export: add 'draft' field to export by @khamui in https://github.com/liqd/a4-meinberlin/pull/4953
- [6962] end session automatically by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4966
- fix(deps): update dependency sass to v1.58.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4975
- templates/\*: rm second budgeting list fixes #4955 and add sr header f… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4962
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4974
- [6968] votes: increase token length to 16 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4969
- translations: makemessages by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4977
- [#6402] tests: refactor budget list to add test for uncovered lines by @philli-m in https://github.com/liqd/a4-meinberlin/pull/4952
- budgeting/views: let token session expire after 12 hours by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4978
- chore(deps): update dependency hiredis to v2.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4898
- Kl 2023 02 moderation rules by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4976
- deps: update and tag a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4980
- chore(deps): update babel monorepo to v7.21.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4979
- chore(deps): update dependency @babel/plugin-transform-modules-commonjs to v7.21.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4985
- Jd 2023 02 codes delete background task by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4965
- Kl 2023 02 wording prop form by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4986
- fix(deps): update dependency react-bootstrap-typeahead to v6.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4996
- chore(deps): update dependency eslint to v8.35.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4997
- budgeting: pass mode=list as url param when posting a token, fixes #… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4993
- apps/budgeting: change wording for back links on moderate form - fixe… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4999
- fix fixtures for voting token by @goapunk in https://github.com/liqd/a4-meinberlin/pull/5001
- assets/input-group: add styling for inputgroups on small screen which… by @philli-m in https://github.com/liqd/a4-meinberlin/pull/5004
- fix(deps): update dependency react-bootstrap-typeahead to v6.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4998
- fix(deps): update dependency react-router-dom to v6.8.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5006
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4990
- apps/budgeting: redirect to referer after token post to keep filters … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/5005
- Jd 2023 02 serializer datetime by @goapunk in https://github.com/liqd/a4-meinberlin/pull/5007
- fix(deps): update dependency swiper to v9.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5008
- chore(deps): update dependency sentry-sdk to v1.16.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/5002
- chore(deps): update dependency whitenoise to v6.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4995
- chore(deps): update dependency faker to v17.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4994
- chore(deps): update dependency stylelint-config-standard-scss to v7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4951
- [7144] budgeting: change export for pb3 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/5009
- apps/budgeting: remove own_votes filter from url when session is ende… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/5011
- translations: makemessages to add new strings by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/5012
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/5013

### New Contributors

- @liqd-translator made their first contribution in https://github.com/liqd/a4-meinberlin/pull/4384

**Full Changelog**: https://github.com/liqd/a4-meinberlin/compare/v2109.1...v2303

# demo-v2302

### What's Changed

- chore(deps): update dependency lint-staged to v13.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4726
- chore(deps): update dependency @babel/core to v7.20.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4729
- [6668] moderator view tests and comp lib by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4725
- moderationtasks/dashboard: fix show mod tasks in pb 1 phase, fixes #4727 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4730
- fix(deps): update dependency mini-css-extract-plugin to v2.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4732
- fix(deps): update dependency postcss-loader to v7.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4733
- assets/details: hide the default arrow on safari fixes #4720 by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4731
- fix(deps): update dependency react-router-dom to v6.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4735
- chore(deps): update dependency eslint to v8.29.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4739
- chore(deps): update dependency stylelint to v14.16.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4740
- chore(deps): update dependency lint-staged to v13.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4742
- chore(deps): update dependency eslint-plugin-n to v15.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4743
- chore(deps): update dependency webpack-cli to v5.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4744
- fix(deps): update dependency mini-css-extract-plugin to v2.7.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4745
- fix(deps): update dependency react-router-dom to v6.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4747
- fix(deps): update dependency sass to v1.56.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4750
- fix(deps): update dependency postcss to v8.4.20 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4751
- a4/dashboard/sidebar/DocumentManagement.jsx: update dashboard by @khamui in https://github.com/liqd/a4-meinberlin/pull/4748
- deps: adding missing deps from a4 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4749
- [issues/updates] small fixes still from planifolia rm by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4752
- Pm 2022 12 a4 deps by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4753
- chore(deps): update dependency django-debug-toolbar to v3.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4741
- chore(deps): update dependency pytest-factoryboy to v2.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4737
- chore(deps): update dependency faker to v15.3.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4734
- assets/list_item: update max width fixes #4657 by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4756
- chore(deps): update dependency isort to v5.11.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4755
- deps: tag and update a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4762
- fix(deps): update dependency css-loader to v6.7.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4769
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4771
- [issues] stage/prod release issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4772
- chore(deps): update dependency eslint-plugin-jest to v27.1.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4775
- fix(deps): update dependency react-router-dom to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4776
- chore(deps): update dependency eslint to v8.30.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4777
- fix(deps): update dependency sass to v1.57.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4778
- [6799] budegting proposal back button by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4773
- fix(deps): update dependency maplibre-gl to v2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4462
- fix(deps): update dependency sass to v1.57.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4781
- chore(deps): update dependency isort to v5.11.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4760
- chore(deps): update dependency easy-thumbnails to v2.8.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4780
- fix(deps): update dependency react-router-dom to v6.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4783
- chore(deps): update dependency isort to v5.11.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4784
- chore(deps): update dependency sentry-sdk to v1.12.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4774
- chore(deps): update babel monorepo to v7.20.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4786
- [6799] tests/budgeting: add tests for back link in detail view by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4785
- fix(deps): update dependency react-router-dom to v6.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4787
- chore(deps): update dependency @babel/plugin-transform-modules-commonjs to v7.20.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4788
- do not explicitly install py requirements only used in a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4790
- deps/python: use moved autoslug repo by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4789
- [#6667] swiper phases by @khamui in https://github.com/liqd/a4-meinberlin/pull/4759
- apps/budgeting: add anchor link and use in list by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4782
- [6876] py packages by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4791
- chore(deps): update dependency stylelint to v14.16.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4793
- replace trans -> translate by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4796
- chore(deps): update dependency django-allauth to v0.52.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4794
- chore(deps): update dependency xlsxwriter to v3.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4792
- chore(deps): update dependency hiredis to v2.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4766
- fix(deps): update dependency jquery to v3.6.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4757
- deps: update leaflet.Markercluster by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4797
- chore(deps): update dependency eslint to v8.31.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4798
- chore(deps): update dependency eslint-plugin-jest to v27.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4800
- fix(deps): update dependency @maplibre/maplibre-gl-leaflet to v0.0.19 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4802
- chore(deps): update dependency husky to v8.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4803
- chore(deps): update dependency xlsxwriter to v3.0.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4799
- [#6908] remove bcrypt and old a2 password hasher by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4808
- chore(deps): update dependency @babel/core to v7.20.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4811
- fix(deps): update dependency babel-loader to v9.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4812
- chore(deps): update dependency xlsxwriter to v3.0.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4813
- js-packages: remove momentjs by @khamui in https://github.com/liqd/a4-meinberlin/pull/4806
- chore(deps): update dependency whitenoise to v6.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4804
- translations: getting latest translations on webplate by @khamui in https://github.com/liqd/a4-meinberlin/pull/4817
- chore(deps): update dependency eslint-plugin-jest to v27.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4821
- fix(deps): update dependency postcss to v8.4.21 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4822
- chore(deps): update dependency markdownlint-cli to v0.33.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4823
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4820
- remove pollyfills for fetch and promise by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4795
- fix(deps): update dependency react-router-dom to v6.6.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4826
- chore(deps): update dependency eslint-plugin-jsx-a11y to v6.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4828
- [6876] remove django-capture-tag by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4805
- webpack: fix order of imports, remove unused css by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4831
- chore(deps): update dependency hiredis to v2.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4830
- chore(deps): update dependency faker to v16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4827
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4833
- chore(deps): update dependency easy-thumbnails to v2.8.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4825
- apps/\* map containing/zoom-buttons: adding role and aria-label by @khamui in https://github.com/liqd/a4-meinberlin/pull/4835
- [6669] apps/moderatorfeedback: change wording by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4819
- [issues] styling release issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4834
- [6876] js packages by @khamui in https://github.com/liqd/a4-meinberlin/pull/4801
- chore(deps): update dependency babel-loader to v9.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4837
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4836
- [issues] notificatio issue and rating unifying by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4838
- [6669] apps/contrib/item-detail: restyle moderator feedback, move status dis… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4818
- chore(deps): update dependency requests to v2.28.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4840
- chore(deps): update dependency faker to v16.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4842
- rename moderatorfeedback by @khamui in https://github.com/liqd/a4-meinberlin/pull/4839
- Ks 2023 01 add black by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4843
- chore(deps): update dependency sentry-sdk to v1.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4841
- chore(deps): update dependency eslint to v8.32.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4846
- [6401] apps/votes: add own votes filter to budgeting list and only show during phase by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4847
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4848
- fix(deps): update dependency swiper to v8.4.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4849
- Jd 2023 01 make translations by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4856
- fix(deps): update dependency react-router-dom to v6.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4861
- apps/notifications: show moderator status in email by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4860
- fix(deps): update dependency acorn to v8.8.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4869
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4858
- Ks 2023 01 filter issues by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4865
- chore(deps): update jest monorepo to v29.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4870
- Ks 2023 01 several tokens in session by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4872
- [issues] Poll styling issues and dep updates by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4859
- README: update installation instruction by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4874
- chore(deps): update dependency sentry-sdk to v1.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4868
- chore(deps): update jest monorepo to v29.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4875
- fix(deps): update dependency react-router-dom to v6.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4877
- tests/budgeting//votes: test storing several tokens in session by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4876
- chore(deps): update dependency eslint to v8.33.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4881
- chore(deps): update dependency eslint-plugin-react to v7.32.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4882
- [6958] apps/budgeting: display map or list as back link text depending on mo… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4879
- fix(deps): update dependency swiper to v8.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4883
- chore(deps): update dependency xlsxwriter to v3.0.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4844
- chore(deps): update dependency faker to v16.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4854
- chore(deps): update dependency isort to v5.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4880
- chore(deps): update dependency pytest to v7.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4845
- [4810]apps/budgeting/controlbar: fix horizontal spacing of filter dro… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4884
- Jd 2023 01 no obsolete translations by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4886
- [6963] VotingToken: use and store hashes instead of codes by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4866
- fix(deps): update dependency sass to v1.58.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4889
- Revert "[6963] VotingToken: use and store hashes instead of codes" by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4892
- budgeting: prevent auto-filling of voting token by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4888
- [#4664]apps/budgeting/SupportBox: Accessibility "Support-Button" (Voi… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4863
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4894
- Ks 2023 03 annotate vote count by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4896
- [6951] apps/budgeting: end session on button click by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4878
- chore(deps): update dependency django to v3.2.17 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4893
- [#6402] apps/budgeting: add vote count to serializer and tile and detail view by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4862
- Jd 2023 01 store codes as hash by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4901
- [7008]apps/budgeting/vote-button: only show vote button if has sessio… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4885
- [#6951]scss/modal: styling modal to match design (depending on a4) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4871
- budgeting/templates/proposal_list: keep url params when token is ente… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4906
- Jd 2023 01 rename accordion by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4902
- Jd 2023 01 fixtures by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4873
- [#6462] add vote to map popups a4 dep by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4903
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4908
- translations: new strings by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4909
- fix(deps): update dependency react-router-dom to v6.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4918
- [4904]apps/ideas & mapideas/dashboard: export as excel missing for bo… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4915
- [6958] apps/budgeting: display "map" as default back-link text, apps/proriza… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4910
- dep: update a4 to apply poll results fix by @khamui in https://github.com/liqd/a4-meinberlin/pull/4919
- chore(deps): update dependency black to v23 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4890
- chore(deps): update dependency xlsxwriter to v3.0.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4905
- chore(deps): update dependency wagtail to v4.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4914
- chore(deps): update dependency sentry-sdk to v1.15.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4923
- chore(deps): update dependency lint-staged to v13.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4921
- [4907]apps/votes: helptext and package size set to 1 mio, instead of … by @khamui in https://github.com/liqd/a4-meinberlin/pull/4916
- [4912]templates/a4dashboard/progress: fix wrong "depublish" by @khamui in https://github.com/liqd/a4-meinberlin/pull/4925
- [4809]modules/detail/phases: fixing line-break and colors of phase st… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4928
- [6669]apps/budgeting/moderator-feedback: detail-info title fontsize s… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4929
- fix(deps): update dependency @fortawesome/fontawesome-free to v6.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4933
- chore(deps): update jest monorepo to v29.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4931
- apps/votes: decrease numbers for token generation batches, download p… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4934
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4935
- chore(deps): update dependency faker to v16.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4932
- [#7008 #6402 tests] list view fixes and tests by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4927
- apps/ideas/views: add all missing annotations in AbstractIdeaListView by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4937
- apps/votes: increase token batch sizes again, batch update the tokens… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4936
- apps/votes: change migration to delete and recreate tables by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4938
- apps/votes/tasks//views: decrease BATCH_SIZE, PACKAGE_SIZE, TOKENS_PE… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4943
- [4853]apps/budgeting/list-item/labels: char limit for ampel labels re… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4941
- chore(deps): update dependency faker to v16.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4944
- budeting/assets/BudgetingProposalList: add space by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4947
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4948
- apps/cms: use model fields for storefront counts by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4940
- Kl 2023 02 update and tag a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4949
- chore(deps): update dependency eslint to v8.34.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4950

**Full Changelog**: https://github.com/liqd/a4-meinberlin/compare/demo-v2211...demo-v2302

## 2212.1

### What's Changed

- deps: tag and update a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4762
- fix(deps): update dependency css-loader to v6.7.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4769
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4771
- [issues] stage/prod release issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4772

**Full Changelog**: https://github.com/liqd/a4-meinberlin/compare/v2212...v2212.1

### Notes:

- last two commits only for release and can be dropped if all features are released

## 2212

### What's Changed

- settings/renovate: enable updating py packages by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4380
- fix(deps): update dependency moment to v2.29.4 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4382
- chore(deps): update dependency django to v3.2.15 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4381
- remove testing-library/react-native by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4387
- fix(deps): update dependency react-sticky-box to v1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4244
- update most dependencies to react 18 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4388
- chore(deps): update actions/cache action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4289
- chore(deps): update dependency husky to v8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4341
- fix(deps): update dependency copy-webpack-plugin to v11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4346
- chore(deps): update dependency django-cloudflare-push to v0.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4390
- fix(deps): update dependency postcss-loader to v7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4354
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4386
- fix(deps): update dependency autoprefixer to v10.4.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4395
- fix(deps): update dependency jquery to v3.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4396
- chore(deps): update dependency pytest to v7.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4393
- chore(deps): update dependency freezegun to v1.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4392
- chore(deps): update dependency python-magic to v0.4.27 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4394
- chore(deps): update dependency django-allauth to v0.51.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4399
- chore(deps): update dependency bcrypt to v3.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4389
- chore(deps): update dependency easy-thumbnails to v2.8.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4391
- chore(deps): update dependency django-ckeditor to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4401
- chore(deps): update dependency django-debug-toolbar to v3.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4402
- chore(deps): update dependency pytest-factoryboy to v2.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4404
- chore(deps): update dependency flake8 to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4411
- chore(deps): update dependency faker to v14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4410
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4409
- makefile: make relase and install with npm legacy-peer-deps by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4413
- chore(deps): update dependency sentry-sdk to v1.9.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4406
- chore(deps): update dependency whitenoise to v6.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4408
- chore(deps): update dependency lint-staged to v13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4415
- chore(deps): update dependency requests to v2.28.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4405
- chore(deps): update dependency pytest to v7.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4416
- chore(deps): update dependency bcrypt to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4417
- chore(deps): update dependency django-enumfield to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4419
- fix(deps): update dependency sass-loader to v13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4424
- chore(deps): update dependency stylelint-config-standard to v28 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4422
- fix(deps): update dependency postcss to v8.4.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4398
- chore(deps): update actions/setup-python action to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4431
- chore(deps): update dependency stylelint to v14.11.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4407
- fix(deps): update dependency mini-css-extract-plugin to v2.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4397
- chore(deps): update dependency markdownlint-cli to v0.32.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4414
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4427
- chore(deps): update dependency webpack-cli to v4.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4428
- fix(deps): update dependency acorn to v8.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4421
- fix(deps): update dependency bootstrap to v5.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4429
- fix(deps): update dependency webpack to v5.74.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4430
- chore(deps): update dependency eslint-plugin-react to v7.31.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4434
- chore(deps): update dependency eslint-plugin-react to v7.31.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4435
- chore(deps): update dependency eslint-plugin-react to v7.31.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4436
- chore(deps): update dependency @testing-library/react to v13.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4308
- settings: remove travis config by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4400
- Kl 2022 09 update a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4426
- fix(deps): update dependency react-bootstrap-typeahead to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4437
- chore(deps): update dependency stylelint-config-standard-scss to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4423
- chore(deps): update dependency eslint-plugin-react to v7.31.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4441
- chore(deps): update babel monorepo to v7.19.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4442
- chore(deps): update dependency wagtail to v2.16.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4440
- chore(deps): update dependency sentry-sdk to v1.9.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4439
- update jest to v29 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4443
- Pm 2022 09 rm planifolia by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4438
- fix(deps): update dependency bootstrap to v5.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4453
- fix(deps): update dependency node-sass to v7.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4454
- assets/\*: additional design fixes due to moving to bs by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4455
- replace node-sass with sass by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4458
- [#6422] django lists: templates/pagination.html: update pagination template by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4451
- package.json//webpack: rm mapbox and replace with maplibre by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4459
- Ks 2022 09 add module types by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4449
- ci: remove frontend coverage app by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4457
- [5044] Kl 2022 09 dashboard token export by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4444
- chore(deps): update dependency eslint-plugin-react to v7.31.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4463
- chore(deps): update jest monorepo to v29.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4465
- fix(deps): update dependency autoprefixer to v10.4.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4466
- chore(deps): update dependency eslint to v8.23.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4467
- Ks 2022 09 module type fixes by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4464
- [5044] apps/votes: add token generation component to dashboard, use async tasks by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4468
- [6421] apps/notifications: send email on moderator feedback to proposal cont… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4469
- fix(deps): update dependency autoprefixer to v10.4.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4472
- Ks 2022 09 proposal form display by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4473
- tests: test dashboard components by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4471
- chore(deps): update babel monorepo to v7.19.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4478
- fix(deps): update dependency autoprefixer to v10.4.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4479
- budgeting/pagination.html: disable threedots buttons by @khamui in https://github.com/liqd/a4-meinberlin/pull/4476
- Pm 2022 09 pagination js basic by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4461
- Ks 2022 09 proposals random sorting by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4475
- chore(deps): update dependency stylelint to v14.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4481
- [6421] apps/budgeting: only sent moderated email to contact saved in form, n… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4482
- [5044 & 6487] dashboard token validation by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4477
- fix(deps): update dependency autoprefixer to v10.4.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4491
- Kl 2022 09 dashboard token perms by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4484
- chore(deps): update dependency stylelint to v14.12.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4492
- fix(deps): update dependency sass to v1.55.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4497
- chore(deps): update dependency django-ckeditor to v6.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4450
- Ks 2022 09 budgeting search filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4496
- add isort config by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4495
- fix deprecated sass functions by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4499
- chore(deps): update dependency eslint-plugin-n to v15.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4498
- webpack: only export a4 into this by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4503
- chore(deps): update dependency eslint to v8.24.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4509
- [#6460]apps/_/assets/_: update render function syntax| deps: update a4 hash t… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4489
- [#6519] Ks 2022 09 budgeting label filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4508
- Kl 2022 09 undo pagination change by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4520
- budgeting/test_propsal_api: test search filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4505
- [#6486] budgeting-list/tiles: adding reference number to tile by @khamui in https://github.com/liqd/a4-meinberlin/pull/4493
- [#6486]budgeting-list/filterbar/search: adding freetext search components by @khamui in https://github.com/liqd/a4-meinberlin/pull/4480
- chore(deps): update dependency faker to v15 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4519
- chore(deps): update dependency django-debug-toolbar to v3.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4512
- chore(deps): update dependency sentry-sdk to v1.9.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4518
- chore(deps): update babel monorepo to v7.19.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4527
- tests/budgeting: test labels filter and labels in serializer by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4524
- [#6425] lighthouse fix for token input by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4526
- apps/votes: change wording, order and slug for voting code dashboard … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4517
- chore(deps): update dependency stylelint to v14.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4528
- chore(deps): update jest monorepo to v29.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4529
- [updates] fixes from style lib removal by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4516
- chore(deps): update dependency pytest-cov to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4531
- chore(deps): update dependency djangorestframework to v3.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4500
- fix(deps): update dependency leaflet to v1.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4501
- [#6422] pagination issues fixes by @khamui in https://github.com/liqd/a4-meinberlin/pull/4513
- Jd 2022 9 revert leaflet by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4533
- [#6486] filter jstests by @khamui in https://github.com/liqd/a4-meinberlin/pull/4530
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4384
- chore(deps): update jest monorepo to v29.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4535
- fix(deps): update dependency postcss to v8.4.17 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4536
- tests: modify django mock by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4541
- chore(deps): update dependency django to v3.2.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4539
- chore(deps): update dependency sentry-sdk to v1.9.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4538
- fix(deps): update dependency leaflet to v1.9.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4543
- jstests: test conditional rendering of filters after click by @khamui in https://github.com/liqd/a4-meinberlin/pull/4540
- [updates] js syntax updating by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4532
- fix(deps): update dependency bootstrap to v5.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4537
- control-bar/filter: fixing behavior & fix spacing (styling) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4534
- fix header image size in plans by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4546
- fix(deps): update dependency sass-loader to v13.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4549
- chore(deps): update dependency eslint to v8.25.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4554
- chore(deps): update dependency eslint-plugin-react to v7.31.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4556
- chore(deps): update dependency @babel/preset-env to v7.19.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4557
- chore(deps): update dependency eslint-plugin-react to v7.31.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4558
- fix(deps): update dependency postcss to v8.4.18 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4560
- chore(deps): update dependency eslint-plugin-promise to v6.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4561
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4563
- [#6519] label on tiles by @khamui in https://github.com/liqd/a4-meinberlin/pull/4542
- assets/dropdown: update focus colour and update aria label, rm pointl… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4562
- chore(deps): update dependency faker to v15.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4559
- chore(deps): update dependency bcrypt to v4.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4555
- chore(deps): update dependency psycopg2-binary to v2.9.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4548
- chore(deps): update jest monorepo to v29.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4564
- chore(deps): update dependency stylelint to v14.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4566
- apps/votes: add more info to task by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4490
- chore(deps): update dependency stylelint-config-standard to v29 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4567
- CategorySelect: manually trigger select2() by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4544
- don't use precompiled psycopg2 for prod by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4571
- Ks 2022 09 support phase by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4545
- chore(deps): update jest monorepo to v29.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4578
- [6536] Kl 2022 10 label filter by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4572
- chore(deps): update dependency eslint-plugin-promise to v6.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4586
- budgeting/map/switchbutton: fix #4523 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4576
- chore(deps): update babel monorepo to v7.19.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4587
- budgeting-list-item/styles: having a label\_\_link class to position th… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4591
- fix(deps): update dependency @fortawesome/fontawesome-free to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4456
- budgeting//contrib/filters: add random ordering to ProposalFilterSet … by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4582
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4579
- apps/item detail templates: use label/badges from model property and … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4585
- filters via router by @khamui in https://github.com/liqd/a4-meinberlin/pull/4573
- chore(deps): update dependency sentry-sdk to v1.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4593
- chore(deps): update dependency eslint to v8.26.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4604
- chore(deps): update dependency sentry-sdk to v1.10.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4603
- budgeting/filter/dropdown: align selectable options left fixes #4598 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4607
- [#6593] deps: wagtail3 update by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4583
- fix(deps): update dependency acorn to v8.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4610
- chore(deps): update jest monorepo to v29.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4613
- [6560] apps/moderator feedback: add new choice and filter to budgeting react list by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4602
- chore(deps): update dependency wagtail to v3.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4612
- assets/poll: remove popper styling and package and update poll styling by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4577
- [#6593] deps: wagtail4 update by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4615
- chore(deps): update dependency psycopg2 to v2.9.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4619
- chore(deps): update dependency psycopg2-binary to v2.9.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4620
- chore(deps): update dependency pytest to v7.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4617
- voting: fix some spelling issues by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4592
- renovate: wagtail < 4.2 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4618
- [6560] [6536] add tests by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4623
- budgeting: add rule to view support also between phases and use rule … by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4606
- fixes #4595 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4627
- Pm 2022 10 styling issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4609
- renovate: use < for allwed versions by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4629
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4625
- chore(deps): update dependency stylelint-config-standard-scss to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4614
- fix(deps): update dependency autoprefixer to v10.4.13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4635
- chore(deps): update dependency eslint-plugin-n to v15.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4637
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4643
- fix(deps): update dependency react-router-dom to v6.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4639
- fix(deps): update dependency babel-loader to v8.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4645
- chore(deps): update dependency stylelint to v14.14.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4647
- fix(deps): update dependency sass to v1.56.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4648
- [6609 ]Ks 2022 10 support btw phases by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4638
- chore(deps): update dependency stylelint-config-standard-scss to v6.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4649
- chore(deps): update dependency eslint-plugin-jest to v27.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4651
- chore(deps): update babel monorepo to v7.20.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4652
- chore(deps): update jest monorepo to v29.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4662
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4653
- chore(deps): update dependency husky to v8.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4663
- Ks 2022 11 support phase tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4655
- chore(deps): update jest monorepo to v29.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4665
- fix(deps): update dependency sass to v1.56.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4666
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4650
- chore(deps): update dependency faker to v15.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4640
- chore(deps): update dependency eslint-plugin-n to v15.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4668
- fix(deps): update dependency webpack to v5.75.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4669
- fix(deps): update dependency sass-loader to v13.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4671
- tests/budgeting: test templatetags by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4670
- chore(deps): update dependency eslint-plugin-jest to v27.1.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4675
- [issues]livequestions/categorySelect: remove select2 fix, styling off but fun… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4636
- chore(deps): update dependency django-filter to v22 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4420
- Ks 2022 11 ampel wording changes by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4679
- fix(deps): update dependency postcss to v8.4.19 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4676
- chore(deps): update dependency stylelint to v14.15.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4680
- Pm 2022 10 a11y errors by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4633
- fix(deps): update dependency babel-loader to v9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4634
- fix(deps): update dependency css-loader to v6.7.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4681
- [technical] budgeting/assests/\*, PlansList: update linting rules and jsx files by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4672
- [issues] filter_bar, switch: update styling to filter buttons fixes #4608 by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4673
- fix labels helptext by @khamui in https://github.com/liqd/a4-meinberlin/pull/4632
- chore(deps): update dependency wagtail to v4.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4621
- Ks 2022 11 add moderator tasks by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4682
- templates/form_fields: add widget_tweaks template tags to use add_err… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4687
- chore(deps): update dependency faker to v15.3.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4685
- chore(deps): update dependency sentry-sdk to v1.11.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4690
- fix(deps): update dependency @fortawesome/fontawesome-free to v6.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4691
- notifications/notify_contact_on_moderator_feedback: change wording as… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4693
- fix(deps): update dependency mini-css-extract-plugin to v2.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4694
- apps/votes/views: use gettext_lazy instead of gettext to fix tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4689
- Ks 2022 11 moderation tasks filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4696
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4700
- tests/budgeting: test moderation task filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4699
- livequestions/CatergorySelect//Filters//QuestionForm: only render cat… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4705
- [6668] display mod things in proposal detail and form by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4688
- [Issues] Pm 2022 11 issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4706
- chore(deps): update dependency zeep to v4.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4702
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4692
- fix(deps): update dependency bootstrap to v5.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4708
- fix(deps): update dependency leaflet to v1.9.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4701
- Kl 2022 11 moderator emails by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4704
- [issues] Pm 2022 11 issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4711
- Ks 2022 11 mod task ordering by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4713
- chore(deps): update dependency sentry-sdk to v1.11.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4710
- chore(deps): update dependency faker to v15.3.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4712
- chore(deps): update dependency webpack-cli to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4695
- Pm 2022 11 semantic html by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4709
- [6668] apps/budgeting/moderation: wording changes by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4715
- apps/polls: remove old migrations by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4716
- [issues] toggle filters btn behavior by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4683
- chore(deps): update dependency flake8 to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4718
- chore(deps): update dependency eslint-plugin-jest to v27.1.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4723
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4724
- add tests for group member perms by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4707
- chore(deps): update dependency lint-staged to v13.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4726
- chore(deps): update dependency @babel/core to v7.20.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4729
- [6668] moderator view tests and comp lib by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4725
- moderationtasks/dashboard: fix show mod tasks in pb 1 phase, fixes #4727 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4730
- fix(deps): update dependency mini-css-extract-plugin to v2.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4732
- fix(deps): update dependency postcss-loader to v7.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4733
- assets/details: hide the default arrow on safari fixes #4720 by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4731
- fix(deps): update dependency react-router-dom to v6.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4735
- chore(deps): update dependency eslint to v8.29.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4739
- chore(deps): update dependency stylelint to v14.16.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4740
- chore(deps): update dependency lint-staged to v13.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4742
- chore(deps): update dependency eslint-plugin-n to v15.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4743
- chore(deps): update dependency webpack-cli to v5.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4744
- fix(deps): update dependency mini-css-extract-plugin to v2.7.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4745
- fix(deps): update dependency react-router-dom to v6.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4747
- fix(deps): update dependency sass to v1.56.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4750
- fix(deps): update dependency postcss to v8.4.20 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4751
- a4/dashboard/sidebar/DocumentManagement.jsx: update dashboard by @khamui in https://github.com/liqd/a4-meinberlin/pull/4748
- deps: adding missing deps from a4 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4749
- [issues/updates] small fixes still from planifolia rm by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4752
- Pm 2022 12 a4 deps by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4753
- chore(deps): update dependency django-debug-toolbar to v3.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4741
- chore(deps): update dependency pytest-factoryboy to v2.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4737
- chore(deps): update dependency faker to v15.3.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4734
- assets/list_item: update max width fixes #4657 by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4756
- chore(deps): update dependency isort to v5.11.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4755

**Full Changelog**: https://github.com/liqd/a4-meinberlin/compare/v2206.1...v2212

### Notes:

- last two commits only for release and can be dropped if all features are released

# demo-v2211

This release is to show the current state of main on demo. So, no commits removing the 3 phase-budgeting.

### What's Changed

- Ks 2021 09 move poll export to a4 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3882
- fix(deps): update dependency autoprefixer to v10.3.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3885
- fix(deps): update dependency postcss to v8.3.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3886
- fix(deps): update dependency webpack to v5.54.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3887
- fix(deps): update dependency webpack to v5.55.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3888
- Ks 2021 09 update poll tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3890
- chore(deps): update dependency eslint-plugin-react to v7.26.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3892
- fix(deps): update dependency autoprefixer to v10.3.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3893
- fix(deps): update dependency postcss to v8.3.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3894
- chore(deps): update dependency lint-staged to v11.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3895
- chore(deps): update dependency markdownlint-cli to v0.29.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3898
- fix(deps): update dependency axios to v0.22.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3896
- fix(deps): update dependency webpack to v5.56.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3897
- fix(deps): update dependency bootstrap to v5.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3899
- fix(deps): update dependency webpack to v5.57.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3900
- fix(deps): update dependency mini-css-extract-plugin to v2.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3901
- chore(deps): update dependency lint-staged to v11.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3903
- fix(deps): update babel monorepo to v7.15.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3904
- fix(deps): update dependency bootstrap to v5.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3905
- fix(deps): update dependency mapbox-gl to v1.13.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3906
- fix(deps): update dependency mini-css-extract-plugin to v2.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3907
- fix(deps): update dependency react-bootstrap-typeahead to v5.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3908
- chore(deps): update dependency eslint-plugin-import to v2.25.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3911
- chore(deps): update dependency webpack-cli to v4.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3909
- fix(deps): update dependency css-loader to v6.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3910
- fix(deps): update dependency sass-loader to v12.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3914
- fix(deps): update dependency axios to v0.23.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3915
- fix(deps): update dependency webpack to v5.58.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3912
- chore(deps): update dependency eslint-plugin-import to v2.25.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3916
- chore(deps): update dependency webpack-cli to v4.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3918
- fix(deps): update dependency webpack to v5.58.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3919
- fix(deps): update dependency postcss-loader to v6.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3920
- fix(deps): update dependency webpack to v5.59.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3921
- chore(deps): update dependency eslint-plugin-promise to v5.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3923
- chore(deps): update dependency husky to v7.0.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3924
- chore(deps): update dependency lint-staged to v11.2.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3925
- fix(deps): update dependency babel-loader to v8.2.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3926
- fix(deps): update dependency mini-css-extract-plugin to v2.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3927
- fix(deps): update dependency postcss to v8.3.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3928
- chore(deps): update dependency lint-staged to v11.2.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3935
- fix(deps): update dependency style-loader to v3.3.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3929
- fix(deps): update dependency axios to v0.24.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3930
- fix(deps): update dependency css-loader to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3936
- fix(deps): update dependency webpack to v5.60.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3931
- chore(deps): update dependency lint-staged to v11.2.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3937
- fix(deps): update dependency sass-loader to v12.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3942
- fix(deps): update babel monorepo to v7.16.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3940
- package.json: deps downgrade mapbox-gl by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3944
- fix(deps): update dependency autoprefixer to v10.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3941
- fix(deps): update dependency webpack to v5.61.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3943
- Scheduled weekly dependency update for week 44 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3939
- fix(deps): update dependency css-loader to v6.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3947
- fix(deps): update dependency mini-css-extract-plugin to v2.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3948
- chore(deps): update dependency stylelint-declaration-strict-value to v1.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3949
- fix(deps): update dependency webpack to v5.62.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3950
- fix(deps): update dependency webpack to v5.62.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3951
- update django to 3.2 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/3945
- chore(deps): update dependency stylelint-config-standard to v23 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3934
- fix(deps): update dependency webpack to v5.63.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3952
- chore(deps): update dependency eslint to v8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3913
- [#4987]budgeting: add proposal serializer and api by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3954
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/3959
- chore(deps): update dependency stylelint to v14.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3960
- fix(deps): update dependency copy-webpack-plugin to v9.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3961
- requirements/prod: use hiredis to silence redis-py warnings by @goapunk in https://github.com/liqd/a4-meinberlin/pull/3967
- fix(deps): pin dependencies by @renovate in https://github.com/liqd/a4-meinberlin/pull/3958
- Scheduled weekly dependency update for week 46 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3957
- budgeting/proposals/list: add react list by @khamui in https://github.com/liqd/a4-meinberlin/pull/3956
- meinberlin/apps/dashboard: added new participatory budget to dashboard by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3953
- fix(deps): update dependency webpack to v5.64.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3962
- fix(deps): update babel monorepo to v7.16.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3972
- [#4987]Makefile//deps/package.json//config:add jest config setup by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3955
- dev: add option to use postgresql in dev environment by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3857
- meinberlin/apps/budgeting & dashboard: added text for third voting ph… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3974
- apps//settings: add votes app with models by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3978
- Kt 2021 11 pagination by @khamui in https://github.com/liqd/a4-meinberlin/pull/3973
- [#4987] apps/budgeting: add switch btn to BudgetingListItem as reusable compo… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3969
- apps/budgeting/proposal-list-item: adding features as moderator feedback e… by @khamui in https://github.com/liqd/a4-meinberlin/pull/3975
- [issues] Cosmetic fixes for detail and list view of proposals and ideas by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3982
- chore(deps): update dependency lint-staged to v12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3963
- [refactor] make icon switch component in react and use in toggles for project overview by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3981
- chore(deps): update dependency stylelint-config-standard to v24 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3965
- Kt 2021 proposalitem features conditions by @khamui in https://github.com/liqd/a4-meinberlin/pull/3984
- apps/votes/models//migrations: change primary key of VotingToken to i… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/3987
- apps/budgeting/proposal-item: using internationalized date by @khamui in https://github.com/liqd/a4-meinberlin/pull/3986
- Scheduled weekly dependency update for week 47 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3979
- chore(deps): update babel monorepo to v7.16.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/3999
- chore(deps): update dependency @testing-library/react to v12.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4000
- meinberlin/templates: added general error message on top of all forms by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3985
- Scheduled weekly dependency update for week 48 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/3997
- apps/budgeting: add ordering filter to API by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4007
- meinberlin/apps/ideas and /contrib: added last edited text and date t… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4006
- meinberlin/apps/bplan: added start and enddate of plan to required fo… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/3993
- fix(deps): update dependency mini-css-extract-plugin to v2.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4001
- fix(deps): update dependency postcss-loader to v6.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4002
- fix(deps): update dependency webpack to v5.64.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4003
- chore(deps): update dependency lint-staged to v12.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4004
- chore(deps): update dependency markdownlint-cli to v0.30.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4005
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4008
- fix(deps): update dependency acorn to v8.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4009
- fix(deps): update dependency postcss to v8.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4010
- apps/budgeting: readd the old list to proposal list for testing and l… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4016
- fix(deps): update dependency copy-webpack-plugin to v10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4012
- chore(deps): update dependency stylelint-config-standard-scss to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4011
- [#4987] apps/budgeting/**tests**: add snapshot for budgeting list without items by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/3995
- apps/documents: loading document js only in template, not globally to… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4015
- Kl 2021 11 more propsal api filters by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4014
- update psycopg2-binary to latest version by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4019
- meinberlin/apps/contrib /ideas /mapideas: added updated and created t… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4013
- Ks 2021 11 add token form to proposal list view by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4020
- assets/js: fix initialisation of blueprint-picker - fixes #4022 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4028
- apps/contrib: make sure ordering filter also works on annotated field… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/3977
- fix(deps): update dependency webpack to v5.65.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4037
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4036
- Sm 2021 12 03 inconsistent error messages issue by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4030
- [#4987] apps/contrib: add dummy count component to be used in budgetList by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4032
- apps/projects plans /contrib /ideas /mapideas /cms: added missing html_tag for… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4041
- apps/plans/templates: fix for PR #4041 syntax error by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4050
- apps/budgeting/proposal-list-item: showing modified or created date by @khamui in https://github.com/liqd/a4-meinberlin/pull/4048
- fix(deps): update dependency sass-loader to v12.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4040
- apps/maps: rm map files to a4 and update imports and deps by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4021
- Pm 2021 12 budgeting cleanup by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4052
- Sm 2021 12 08 comments missing translations issue by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4049
- Scheduled weekly dependency update for week 49 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4035
- budgeting/templates/proposal-list: only show token form for 3 phase m… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4054
- templates: blocktrans blocks refactored in all apps where these were not in 1 line by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4055
- chore(deps): update babel monorepo to v7.16.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4056
- fix(deps): update dependency postcss to v8.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4057
- apps/budgeting: add vote button component and template tag and load v… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4051
- apps/budgeting: add filter info and choices to proposal API by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4062
- translations: add missing speech mark and make po by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4061
- Kt 2021 11 proposal filter bar by @khamui in https://github.com/liqd/a4-meinberlin/pull/3994
- Kt 2021 12 js tests by @khamui in https://github.com/liqd/a4-meinberlin/pull/4053
- apps/votes: added widget to voting form by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4033
- fix(deps): update dependency copy-webpack-plugin to v10.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4058
- fix(deps): update dependency node-sass to v7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4039
- chore(deps): update dependency @testing-library/react-native to v9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4038
- Release frontend issues including poll by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4064
- apps/budgeting/api: more info in API and serializer by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4063
- Pyup scheduled update 2021 12 13 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4060
- apps/budgeting: fix list items - moderatorfeedback by @khamui in https://github.com/liqd/a4-meinberlin/pull/4073
- [#50499] restrict moderation to not change projects by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4068
- apps/budgeting/proposal-list/filters: adjusting filters to new backend info by @khamui in https://github.com/liqd/a4-meinberlin/pull/4072
- Ks 2021 12 voting api by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4067
- apps/budgeting/proposal-list-item/voting: fixing glitch with voting (… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4075
- budgeting/templatetags/react_proposals_vote: add more info to templat… by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4076
- chore(deps): update dependency lint-staged to v12.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4083
- chore(deps): update dependency eslint to v8.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4084
- fix(deps): update dependency copy-webpack-plugin to v10.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4085
- apps/budgeting/proposal-item-detail/voting: making voting on detail view work by @khamui in https://github.com/liqd/a4-meinberlin/pull/4079
- settings/base.py: updated ck config to incl iframely public endpoint … by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4081
- [#5135] tests/budgeting /ideas /mapideas /projects: added missing tests for r… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4077
- apps/budgeting/filters: showing icons of every category by @khamui in https://github.com/liqd/a4-meinberlin/pull/4080
- settings/base.py: reconfig embed provider to fix #4071 by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4091
- Scheduled weekly dependency update for week 51 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4082
- chore(deps): update dependency stylelint to v14.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4093
- apps/budgeting: switch category and archived filters by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4092
- apps/budgeting/filters: make initial fetch with defaults (querystring) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4102
- Revert "settings/base.py: reconfig embed provider to fix #4071" by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4104
- Revert "settings/base.py: updated ck config to incl iframely public endpoint …" by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4105
- apps/projectcontainers/tabs: using data-bs-toggle by @khamui in https://github.com/liqd/a4-meinberlin/pull/4108
- apps/budgeting/js-tests: FilterBar.jsx and FilterBarDropdown.jsx by @khamui in https://github.com/liqd/a4-meinberlin/pull/4088
- apps/budgeting/proposal-list-item/badges: adding point_label propoert… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4113
- [#5049] Kl 2021 12 restrict moderators by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4111
- Ks 2021 12 token voting permissions by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4106
- Pm 2021 12 styling issues jan milestone by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4112
- chore(deps): update dependency lint-staged to v12.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4116
- fix(deps): update dependency node-sass to v7.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4117
- chore(deps): update dependency eslint-plugin-react to v7.28.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4118
- fix(deps): update dependency acorn to v8.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4119
- assets/buttons: adding better focus behaviour for button light //list… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4120
- Ks 2021 12 votes tests by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4123
- budgeting/assets/VoteButton: add tabindex so vote is tabable by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4122
- Scheduled weekly dependency update for week 52 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4115
- deps: update and tag a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4125
- [#5042] release translations by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4126
- chore(deps): update babel monorepo to v7.16.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4128
- chore(deps): update dependency lint-staged to v12.1.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4129
- fix(deps): pin dependencies by @renovate in https://github.com/liqd/a4-meinberlin/pull/3998
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4131
- Scheduled weekly dependency update for week 01 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4127
- fix(deps): update dependency autoprefixer to v10.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4130
- base.py: add variable to assign embed_provider url via admin by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4132
- tests/budgeting: test proposals api and serializer by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4133
- tests/documents/rules /offlineevents/rules /plans/rules: group member… by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4110
- [#4126 (comment)] apps/budgeting: consolidate wording proposal list by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4136
- [#5051(part 1] Installing async comments and styling by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4066
- deps/py: update Django to 3.2.11 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4138
- Ks 2022 01 store token in session by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4134
- apps/plans: fix plan list translations by moving strings to variables in PlansList.jsx by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4140
- Ks 2022 01 plans detail tiny fix by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4141
- apps/livequestions apps/plans: fixed missing translations by moving translation strings into variables at top of files in all affected jsx files by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4151
- chore(deps): update babel monorepo to v7.16.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4143
- chore(deps): update dependency lint-staged to v12.1.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4144
- fix(deps): update dependency autoprefixer to v10.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4145
- fix(deps): update dependency jest to v27.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4146
- fix(deps): update dependency mapbox-gl to v1.13.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4147
- fix(deps): update dependency mini-css-extract-plugin to v2.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4148
- chore(deps): update dependency eslint to v8.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4156
- fix(deps): update dependency mini-css-extract-plugin to v2.5.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4157
- fix(deps): update dependency webpack to v5.66.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4158
- fix(deps): update dependency axios to v0.25.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4159
- chore(deps): update dependency lint-staged to v12.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4160
- django-admin: fix custom CK editor fields by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4168
- Move translations in JSX-Files to variables by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4172
- Scheduled weekly dependency update for week 05 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4173
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4162
- chore(deps): update dependency webpack-cli to v4.9.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4163
- fix(deps): update dependency copy-webpack-plugin to v10.2.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4164
- fix(deps): update dependency mini-css-extract-plugin to v2.5.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4169
- fix(deps): update dependency postcss to v8.4.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4175
- chore(deps): update dependency eslint to v8.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4174
- apps/plans: change participation choices and adapt old plans by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4186
- Ks 2022 02 participation filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4189
- apps/plans/forms//modal//plan_form: add form field to modal, adapt in… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4184
- documentation: adding howto testing emails in mB by @khamui in https://github.com/liqd/a4-meinberlin/pull/4191
- [#5404] apps/organisations: make organisation slugs editable in django-form by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4188
- [#5404] apps/projects: show editable project slug field in django-form by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4192
- ci: upgrade container to ubuntu 20.04 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4193
- Scheduled weekly dependency update for week 08 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4190
- apps/plans: add participation field info to plan detail by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4195
- tests/users: add testing of initator rights in other organisations by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4196
- comment styling to match design by @khamui in https://github.com/liqd/a4-meinberlin/pull/4185
- config: set ckeditor provider from local.py by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4182
- chore(deps): update dependency eslint-plugin-promise to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4086
- chore(deps): update dependency lint-staged to v12.3.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4165
- chore(deps): update dependency stylelint to v14.5.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4166
- fix(deps): update dependency webpack to v5.69.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4167
- fix(deps): update dependency jest to v27.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4180
- plans/FilterRadio//FilterSecondary: refactor to ensure keyboard acces… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4194
- fix(deps): update dependency css-loader to v6.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4179
- chore(deps): update dependency markdownlint-cli to v0.31.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4178
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4177
- fix(deps): update dependency @fortawesome/fontawesome-free to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4181
- tests/projects/rules: added test to show initiator vs group member rights by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4203
- Ks 2022 02 csrf failure template by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4202
- Ks 2022 02 csrf failure template 2 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4204
- [5378] appd/embed: remove embed code from project and linkage basic dashboar… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4205
- Kl 2022 02 translations by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4206
- deps/js: remove axios by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4209
- deps: update a4 - for new comment date format by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4210
- Pm 2022 02 filter a11y tweaks by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4201
- chore(deps): update dependency @testing-library/react to v12.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4212
- fix(deps): update dependency postcss to v8.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4213
- fix(deps): update dependency react-bootstrap-typeahead to v5.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4214
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4215
- fix(deps): update dependency sass-loader to v12.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4216
- Pm 2022 03 issues a11y by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4223
- apps/bplan/tasks: fix UnicodeDecodeError to return None to be handled… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4228
- Pm 2022 03 issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4234
- Scheduled weekly dependency update for week 09 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4211
- chore(deps): update dependency stylelint-config-standard to v25 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4219
- chore(deps): update actions/setup-python action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4218
- chore(deps): update actions/checkout action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4224
- chore(deps): update actions/setup-node action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4217
- chore(deps): update dependency eslint-plugin-react to v7.29.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4238
- fix(deps): update dependency postcss to v8.4.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4240
- chore(deps): update dependency lint-staged to v12.3.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4239
- fix(deps): update dependency css-loader to v6.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4241
- fix(deps): update dependency webpack to v5.70.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4243
- fix(deps): update dependency css-loader to v6.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4245
- apps/plans & apps/plans/templates: default text for participation explanation by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4233
- Ks 2022 03 use project admin form from a4 by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4236
- Scheduled weekly dependency update for week 10 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4237
- Pm 2022 03 issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4246
- Revert "fix(deps): update dependency @fortawesome/fontawesome-free to v6" by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4247
- Kl 2022 03 update a4 translate by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4248
- comments_async/date: break date into new line by @khamui in https://github.com/liqd/a4-meinberlin/pull/4231
- Pm 2022 03 milestone issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4249
- fix(deps): update dependency mini-css-extract-plugin to v2.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4242
- comments_async/filter/search: clear button fixes #4255 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4259
- apps/plans & adhocracy4/comments_async: wording issues by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4258
- style glitches bugfix4252 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4260
- debs: update a4 for comment issues by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4261
- apps/notifications: take absolute url of comment, not item commented on by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4262
- [#5629] meinberlin/templates: updated header to latest berlin.de version by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4264
- modul/vorhaben/level-of-participation: styles fix infobox on vorhaben… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4265
- chore(deps): update babel monorepo to v7.17.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4268
- chore(deps): update dependency @testing-library/react to v12.1.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4269
- plan/detail/translations: fixing read less and make translations by @khamui in https://github.com/liqd/a4-meinberlin/pull/4271
- Scheduled weekly dependency update for week 11 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4267
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4270
- deps/github: use https to clone a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4272
- fix(deps): update dependency autoprefixer to v10.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4273
- fix(deps): update dependency postcss to v8.4.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4274
- debs: update a4 for comments in poll issue by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4278
- assets/a4-comments: add margin to top for templates with no bottom ma… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4279
- deps: use tagged a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4280
- Revert "fix(deps): update dependency mapbox-gl to v1.13.2" by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4282
- chore(deps): update dependency @babel/core to v7.17.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4284
- chore(deps): update dependency lint-staged to v12.3.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4285
- fix(deps): update dependency autoprefixer to v10.4.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4286
- deps: excluding mapbox from being updated by renovate by @khamui in https://github.com/liqd/a4-meinberlin/pull/4291
- deps: excluding mapbox from being updated by renovate by @khamui in https://github.com/liqd/a4-meinberlin/pull/4292
- fix(deps): update dependency postcss to v8.4.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4287
- chore(deps): update dependency stylelint to v14.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4288
- account: add password reset unknown email email template, add setting… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4293
- account: unknown account mail wording update by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4294
- meinberlin/apps/contrib: add missing account messages translations by @sabinammm in https://github.com/liqd/a4-meinberlin/pull/4296
- config: remove captcha_url by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4297
- tests: add missing CAPTCHA_URL by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4304
- chore(deps): update dependency stylelint to v14.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4299
- fix(deps): update dependency babel-loader to v8.2.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4300
- chore(deps): update dependency @testing-library/react-native to v9.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4301
- chore(deps): update dependency eslint to v8.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4302
- fix(deps): update dependency moment to v2.29.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4306
- fix(deps): update dependency webpack to v5.71.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4307
- chore(deps): update dependency eslint-plugin-import to v2.26.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4309
- chore(deps): update dependency @testing-library/react to v12.1.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4311
- chore(deps): update babel monorepo to v7.17.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4310
- chore(deps): update dependency eslint to v8.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4312
- fix(deps): update dependency webpack to v5.72.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4313
- Scheduled weekly dependency update for week 16 by @pyup-bot in https://github.com/liqd/a4-meinberlin/pull/4314
- fix(deps): update dependency moment to v2.29.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4316
- tests/newsletter: check that not choosing project does give an error … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4321
- apps/notifications: remove unused template tag by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4320
- chore(deps): update dependency lint-staged to v12.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4315
- chore(deps): update dependency stylelint to v14.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4317
- fix(deps): update dependency leaflet to v1.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4318
- apps/newsletters: make clean more robust by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4322
- fix(deps): update dependency autoprefixer to v10.4.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4324
- fix(deps): update dependency babel-loader to v8.2.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4325
- fix(deps): update dependency acorn to v8.7.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4328
- chore(deps): update dependency @testing-library/react-native to v9.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4330
- chore(deps): update dependency lint-staged to v12.4.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4331
- chore(deps): update dependency eslint to v8.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4326
- chore(deps): update dependency stylelint to v14.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4332
- chore(deps): update babel monorepo to v7.17.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4334
- chore(deps): update dependency stylelint to v14.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4335
- fix(deps): update dependency autoprefixer to v10.4.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4336
- fix(deps): update dependency postcss to v8.4.13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4337
- chore(deps): update dependency stylelint to v14.8.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4339
- chore(deps): update dependency eslint to v8.15.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4340
- fix(deps): update dependency webpack to v5.72.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4343
- chore(deps): update babel monorepo to v7.17.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4345
- chore(deps): update dependency stylelint to v14.8.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4348
- fix(deps): update dependency postcss to v8.4.14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4349
- chore(deps): update babel monorepo to v7.18.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4350
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4351
- chore(deps): update dependency lint-staged to v12.4.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4352
- chore(deps): update dependency stylelint to v14.8.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4353
- captcheck.js: fix typo for switch aria-label by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4355
- [5929] apps/plans: add explanation to export by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4363
- apps/bplan: do not use filename from url, make one - fixes #4356 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4364
- deps: use own version of django-autoslug with fix - fixes #4366 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4367
- settings/renovate: enable updating py packages by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4380
- fix(deps): update dependency moment to v2.29.4 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4382
- chore(deps): update dependency django to v3.2.15 [security] by @renovate in https://github.com/liqd/a4-meinberlin/pull/4381
- remove testing-library/react-native by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4387
- fix(deps): update dependency react-sticky-box to v1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4244
- update most dependencies to react 18 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4388
- chore(deps): update actions/cache action to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4289
- chore(deps): update dependency husky to v8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4341
- fix(deps): update dependency copy-webpack-plugin to v11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4346
- chore(deps): update dependency django-cloudflare-push to v0.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4390
- fix(deps): update dependency postcss-loader to v7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4354
- chore(deps): update babel monorepo by @renovate in https://github.com/liqd/a4-meinberlin/pull/4386
- fix(deps): update dependency autoprefixer to v10.4.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4395
- fix(deps): update dependency jquery to v3.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4396
- chore(deps): update dependency pytest to v7.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4393
- chore(deps): update dependency freezegun to v1.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4392
- chore(deps): update dependency python-magic to v0.4.27 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4394
- chore(deps): update dependency django-allauth to v0.51.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4399
- chore(deps): update dependency bcrypt to v3.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4389
- chore(deps): update dependency easy-thumbnails to v2.8.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4391
- chore(deps): update dependency django-ckeditor to v6.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4401
- chore(deps): update dependency django-debug-toolbar to v3.6.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4402
- chore(deps): update dependency pytest-factoryboy to v2.5.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4404
- chore(deps): update dependency flake8 to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4411
- chore(deps): update dependency faker to v14 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4410
- chore(deps): update eslint packages by @renovate in https://github.com/liqd/a4-meinberlin/pull/4409
- makefile: make relase and install with npm legacy-peer-deps by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4413
- chore(deps): update dependency sentry-sdk to v1.9.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4406
- chore(deps): update dependency whitenoise to v6.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4408
- chore(deps): update dependency lint-staged to v13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4415
- chore(deps): update dependency requests to v2.28.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4405
- chore(deps): update dependency pytest to v7.1.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4416
- chore(deps): update dependency bcrypt to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4417
- chore(deps): update dependency django-enumfield to v3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4419
- fix(deps): update dependency sass-loader to v13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4424
- chore(deps): update dependency stylelint-config-standard to v28 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4422
- fix(deps): update dependency postcss to v8.4.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4398
- chore(deps): update actions/setup-python action to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4431
- chore(deps): update dependency stylelint to v14.11.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4407
- fix(deps): update dependency mini-css-extract-plugin to v2.6.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4397
- chore(deps): update dependency markdownlint-cli to v0.32.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4414
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4427
- chore(deps): update dependency webpack-cli to v4.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4428
- fix(deps): update dependency acorn to v8.8.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4421
- fix(deps): update dependency bootstrap to v5.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4429
- fix(deps): update dependency webpack to v5.74.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4430
- chore(deps): update dependency eslint-plugin-react to v7.31.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4434
- chore(deps): update dependency eslint-plugin-react to v7.31.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4435
- chore(deps): update dependency eslint-plugin-react to v7.31.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4436
- chore(deps): update dependency @testing-library/react to v13.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4308
- settings: remove travis config by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4400
- Kl 2022 09 update a4 by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4426
- fix(deps): update dependency react-bootstrap-typeahead to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4437
- chore(deps): update dependency stylelint-config-standard-scss to v5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4423
- chore(deps): update dependency eslint-plugin-react to v7.31.7 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4441
- chore(deps): update babel monorepo to v7.19.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4442
- chore(deps): update dependency wagtail to v2.16.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4440
- chore(deps): update dependency sentry-sdk to v1.9.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4439
- update jest to v29 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4443
- Pm 2022 09 rm planifolia by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4438
- fix(deps): update dependency bootstrap to v5.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4453
- fix(deps): update dependency node-sass to v7.0.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4454
- assets/\*: additional design fixes due to moving to bs by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4455
- replace node-sass with sass by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4458
- [#6422] django lists: templates/pagination.html: update pagination template by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4451
- package.json//webpack: rm mapbox and replace with maplibre by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4459
- Ks 2022 09 add module types by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4449
- ci: remove frontend coverage app by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4457
- [5044] Kl 2022 09 dashboard token export by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4444
- chore(deps): update dependency eslint-plugin-react to v7.31.8 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4463
- chore(deps): update jest monorepo to v29.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4465
- fix(deps): update dependency autoprefixer to v10.4.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4466
- chore(deps): update dependency eslint to v8.23.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4467
- Ks 2022 09 module type fixes by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4464
- [5044] apps/votes: add token generation component to dashboard, use async tasks by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4468
- [6421] apps/notifications: send email on moderator feedback to proposal cont… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4469
- fix(deps): update dependency autoprefixer to v10.4.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4472
- Ks 2022 09 proposal form display by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4473
- tests: test dashboard components by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4471
- chore(deps): update babel monorepo to v7.19.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4478
- fix(deps): update dependency autoprefixer to v10.4.11 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4479
- budgeting/pagination.html: disable threedots buttons by @khamui in https://github.com/liqd/a4-meinberlin/pull/4476
- Pm 2022 09 pagination js basic by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4461
- Ks 2022 09 proposals random sorting by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4475
- chore(deps): update dependency stylelint to v14.12.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4481
- [6421] apps/budgeting: only sent moderated email to contact saved in form, n… by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4482
- [5044 & 6487] dashboard token validation by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4477
- fix(deps): update dependency autoprefixer to v10.4.12 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4491
- Kl 2022 09 dashboard token perms by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4484
- chore(deps): update dependency stylelint to v14.12.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4492
- fix(deps): update dependency sass to v1.55.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4497
- chore(deps): update dependency django-ckeditor to v6.5.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4450
- Ks 2022 09 budgeting search filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4496
- add isort config by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4495
- fix deprecated sass functions by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4499
- chore(deps): update dependency eslint-plugin-n to v15.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4498
- webpack: only export a4 into this by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4503
- chore(deps): update dependency eslint to v8.24.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4509
- [#6460]apps/_/assets/_: update render function syntax| deps: update a4 hash t… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4489
- [#6519] Ks 2022 09 budgeting label filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4508
- Kl 2022 09 undo pagination change by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4520
- budgeting/test_propsal_api: test search filter by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4505
- [#6486] budgeting-list/tiles: adding reference number to tile by @khamui in https://github.com/liqd/a4-meinberlin/pull/4493
- [#6486]budgeting-list/filterbar/search: adding freetext search components by @khamui in https://github.com/liqd/a4-meinberlin/pull/4480
- chore(deps): update dependency faker to v15 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4519
- chore(deps): update dependency django-debug-toolbar to v3.7.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4512
- chore(deps): update dependency sentry-sdk to v1.9.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4518
- chore(deps): update babel monorepo to v7.19.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4527
- tests/budgeting: test labels filter and labels in serializer by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4524
- [#6425] lighthouse fix for token input by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4526
- apps/votes: change wording, order and slug for voting code dashboard … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4517
- chore(deps): update dependency stylelint to v14.13.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4528
- chore(deps): update jest monorepo to v29.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4529
- [updates] fixes from style lib removal by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4516
- chore(deps): update dependency pytest-cov to v4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4531
- chore(deps): update dependency djangorestframework to v3.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4500
- fix(deps): update dependency leaflet to v1.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4501
- [#6422] pagination issues fixes by @khamui in https://github.com/liqd/a4-meinberlin/pull/4513
- Jd 2022 9 revert leaflet by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4533
- [#6486] filter jstests by @khamui in https://github.com/liqd/a4-meinberlin/pull/4530
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4384
- chore(deps): update jest monorepo to v29.1.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4535
- fix(deps): update dependency postcss to v8.4.17 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4536
- tests: modify django mock by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4541
- chore(deps): update dependency django to v3.2.16 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4539
- chore(deps): update dependency sentry-sdk to v1.9.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4538
- fix(deps): update dependency leaflet to v1.9.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4543
- jstests: test conditional rendering of filters after click by @khamui in https://github.com/liqd/a4-meinberlin/pull/4540
- [updates] js syntax updating by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4532
- fix(deps): update dependency bootstrap to v5.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4537
- control-bar/filter: fixing behavior & fix spacing (styling) by @khamui in https://github.com/liqd/a4-meinberlin/pull/4534
- fix header image size in plans by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4546
- fix(deps): update dependency sass-loader to v13.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4549
- chore(deps): update dependency eslint to v8.25.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4554
- chore(deps): update dependency eslint-plugin-react to v7.31.9 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4556
- chore(deps): update dependency @babel/preset-env to v7.19.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4557
- chore(deps): update dependency eslint-plugin-react to v7.31.10 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4558
- fix(deps): update dependency postcss to v8.4.18 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4560
- chore(deps): update dependency eslint-plugin-promise to v6.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4561
- chore(deps): update dependency stylelint-declaration-strict-value to v1.9.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4563
- [#6519] label on tiles by @khamui in https://github.com/liqd/a4-meinberlin/pull/4542
- assets/dropdown: update focus colour and update aria label, rm pointl… by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4562
- chore(deps): update dependency faker to v15.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4559
- chore(deps): update dependency bcrypt to v4.0.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4555
- chore(deps): update dependency psycopg2-binary to v2.9.4 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4548
- chore(deps): update jest monorepo to v29.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4564
- chore(deps): update dependency stylelint to v14.14.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4566
- apps/votes: add more info to task by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4490
- chore(deps): update dependency stylelint-config-standard to v29 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4567
- CategorySelect: manually trigger select2() by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4544
- don't use precompiled psycopg2 for prod by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4571
- Ks 2022 09 support phase by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4545
- chore(deps): update jest monorepo to v29.2.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4578
- [6536] Kl 2022 10 label filter by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4572
- chore(deps): update dependency eslint-plugin-promise to v6.1.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4586
- budgeting/map/switchbutton: fix #4523 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4576
- chore(deps): update babel monorepo to v7.19.6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4587
- budgeting-list-item/styles: having a label\_\_link class to position th… by @khamui in https://github.com/liqd/a4-meinberlin/pull/4591
- fix(deps): update dependency @fortawesome/fontawesome-free to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4456
- budgeting//contrib/filters: add random ordering to ProposalFilterSet … by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4582
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4579
- apps/item detail templates: use label/badges from model property and … by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4585
- filters via router by @khamui in https://github.com/liqd/a4-meinberlin/pull/4573
- chore(deps): update dependency sentry-sdk to v1.10.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4593
- chore(deps): update dependency eslint to v8.26.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4604
- chore(deps): update dependency sentry-sdk to v1.10.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4603
- budgeting/filter/dropdown: align selectable options left fixes #4598 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4607
- [#6593] deps: wagtail3 update by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4583
- fix(deps): update dependency acorn to v8.8.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4610
- chore(deps): update jest monorepo to v29.2.2 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4613
- [6560] apps/moderator feedback: add new choice and filter to budgeting react list by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4602
- chore(deps): update dependency wagtail to v3.0.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4612
- assets/poll: remove popper styling and package and update poll styling by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4577
- [#6593] deps: wagtail4 update by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4615
- chore(deps): update dependency psycopg2 to v2.9.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4619
- chore(deps): update dependency psycopg2-binary to v2.9.5 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4620
- chore(deps): update dependency pytest to v7.2.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4617
- voting: fix some spelling issues by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4592
- renovate: wagtail < 4.2 by @goapunk in https://github.com/liqd/a4-meinberlin/pull/4618
- [6560] [6536] add tests by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4623
- budgeting: add rule to view support also between phases and use rule … by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4606
- fixes #4595 by @khamui in https://github.com/liqd/a4-meinberlin/pull/4627
- Pm 2022 10 styling issues by @phillimorland in https://github.com/liqd/a4-meinberlin/pull/4609
- renovate: use < for allwed versions by @fuzzylogic2000 in https://github.com/liqd/a4-meinberlin/pull/4629
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4625
- chore(deps): update dependency stylelint-config-standard-scss to v6 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4614
- fix(deps): update dependency autoprefixer to v10.4.13 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4635
- chore(deps): update dependency eslint-plugin-n to v15.4.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4637
- Translations update from LIQD Weblate by @liqd-translator in https://github.com/liqd/a4-meinberlin/pull/4643
- fix(deps): update dependency react-router-dom to v6.4.3 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4639
- fix(deps): update dependency babel-loader to v8.3.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4645
- chore(deps): update dependency stylelint to v14.14.1 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4647
- fix(deps): update dependency sass to v1.56.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4648
- [6609 ]Ks 2022 10 support btw phases by @Rineee in https://github.com/liqd/a4-meinberlin/pull/4638
- chore(deps): update dependency stylelint-config-standard-scss to v6.1.0 by @renovate in https://github.com/liqd/a4-meinberlin/pull/4649
- chore(deps): u
