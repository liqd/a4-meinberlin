/* this code is used in the newsletter form to display a project
   dropdown when the user selects that he/she wants to send the
   newsletter to all followers of a project */

const $ = require('jquery')

const PROJECT_RECEIVERS = '2'
const ORGANISATION_RECEIVERS = '1'
const INITIATOR_RECEIVERS = '3'

$(function () {
  const $receiverSelection = $('#receiver-selection')
  const $projectSelection = $('#selection-project')
  const $organisationSelection = $('#selection-organisation')

  if (!$receiverSelection.length) return

  function selectedReceivers () {
    const $checked = $receiverSelection.find('input[type="radio"]:checked')
    return $checked.length ? String($checked.val()) : ''
  }

  function hideSelection () {
    $organisationSelection.hide()
    $projectSelection.hide()
  }

  function showField () {
    hideSelection()

    const receivers = selectedReceivers()
    if (receivers === PROJECT_RECEIVERS) {
      $projectSelection.show()
    } else if (
      receivers === ORGANISATION_RECEIVERS ||
      receivers === INITIATOR_RECEIVERS
    ) {
      $organisationSelection.show()
    }
  }

  $receiverSelection.on('change', showField)
  $receiverSelection.find('input[type="radio"]').on('change', showField)

  showField()
})
