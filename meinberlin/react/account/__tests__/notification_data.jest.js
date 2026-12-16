import { escapeHtml, notificationsData } from '../notification_data'

describe('notification message escaping', () => {
  it('escapes untrusted values but keeps the link markup', () => {
    const title = notificationsData.interactions.userSupportedProposal(
      '<img src=x onerror=alert(1)>',
      '/projekte/test/'
    )

    expect(title).toContain('<a href="/projekte/test/">')
    expect(title).toContain('&lt;img src=x onerror=alert(1)&gt;')
    expect(title).not.toContain('<img')
  })

  it('escapes quotes in URL attribute values', () => {
    const title = notificationsData.interactions.userSupportedProposal(
      'Projekt',
      '"><script>alert(1)</script>'
    )

    expect(title).not.toContain('"><script>')
    expect(title).toContain(
      '&quot;&gt;&lt;script&gt;alert(1)&lt;/script&gt;'
    )
  })

  it('escapes offline event names', () => {
    const title = notificationsData.followedProjects.offlineEvent(
      '<img src=x onerror=alert(1)>',
      'Projekt',
      '/projekte/test/',
      '01.01.2026',
      '12:00',
      '/link'
    )

    expect(title).not.toContain('<img')
    expect(title).toContain('&lt;img')
  })

  it('escapeHtml escapes all special characters', () => {
    expect(escapeHtml('<&>"\'')).toBe('&lt;&amp;&gt;&quot;&#39;')
  })
})
