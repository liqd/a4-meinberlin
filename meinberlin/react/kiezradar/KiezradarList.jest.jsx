import React from 'react'
import { fireEvent, render, screen, waitFor } from '@testing-library/react'

import { KiezNotificationToggle } from './KiezradarList'
import { updateItem } from '../contrib/helpers'

jest.mock('../contrib/helpers', () => ({
  updateItem: jest.fn()
}))

const kiezradar = {
  id: 1,
  name: 'My Kiez',
  notifications_enabled: false
}

function renderToggle (props = {}) {
  const onUpdate = jest.fn()
  const onError = jest.fn()
  render(
    <KiezNotificationToggle
      kiezradar={kiezradar}
      apiUrl="/api/kiezradar/"
      onUpdate={onUpdate}
      onError={onError}
      errorText="Update failed"
      {...props}
    />
  )
  return { onUpdate, onError }
}

beforeEach(() => {
  jest.clearAllMocks()
})

test('enabling notifications patches the Kiez and reports the result', async () => {
  const updatedKiezradar = { ...kiezradar, notifications_enabled: true }
  updateItem.mockResolvedValue({
    ok: true,
    json: async () => updatedKiezradar
  })
  const { onUpdate } = renderToggle()

  const toggle = screen.getByRole('checkbox')
  expect(toggle).not.toBeChecked()

  fireEvent.click(toggle)

  expect(toggle).toBeChecked()
  expect(updateItem).toHaveBeenCalledWith(
    { notifications: true },
    '/api/kiezradar/1/',
    'PATCH'
  )
  await waitFor(() => expect(onUpdate).toHaveBeenCalledWith(updatedKiezradar))
})

test('a failed update reverts the toggle and shows an error', async () => {
  updateItem.mockResolvedValue({ ok: false })
  const { onError } = renderToggle()

  const toggle = screen.getByRole('checkbox')
  fireEvent.click(toggle)

  await waitFor(() => expect(toggle).not.toBeChecked())
  expect(onError).toHaveBeenCalledWith('Update failed')
})
