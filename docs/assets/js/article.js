// ABOUTME: Identifies position columns by their headings and separates aerodrome entries.
// ABOUTME: Applies the same article styling after instant navigation.
;(() => {
  function positions(article) {
    for (const table of article.querySelectorAll('table')) {
      const headers = Array.from(table.tHead?.rows[0]?.cells || [], (cell) => cell.textContent.trim())
      if (!headers.includes('Frequency')) continue
      table.dataset.positions = ''
      for (const row of table.querySelectorAll('tbody tr')) {
        for (const cell of row.cells) {
          const heading = headers[cell.cellIndex]
          if (heading === 'Frequency') cell.dataset.field = 'frequency'
          if (heading === 'Login ID' || heading === 'Logon ID') cell.dataset.field = 'login'
          if (heading === 'Usage' && ['Primary', 'Secondary'].includes(cell.textContent.trim())) {
            cell.dataset.usage = cell.textContent.trim()
          }
        }
      }
    }
  }

  function aerodromes(article) {
    if (!article.querySelector('[data-family="changes"]')) return
    for (const heading of article.querySelectorAll('h3')) {
      const match = heading.textContent.match(/^([A-Z]{4}):\s+(.+)$/)
      if (!match) continue
      const badge = document.createElement('span')
      badge.textContent = match[1]
      badge.className = 'airport-code'
      const prefix = heading.firstChild
      if (prefix.nodeType !== Node.TEXT_NODE || !prefix.data.startsWith(match[1])) continue
      prefix.deleteData(0, 5)
      heading.prepend(badge)
      heading.dataset.airport = ''
    }
  }

  function overviewLinks() {
    for (const label of document.querySelectorAll('.md-sidebar--primary a.md-nav__link > .md-ellipsis')) {
      const title = label.textContent.trim()
      const match = title.match(/^.+ (Overview(?: and General Rules)?)$/)
      if (match) {
        label.parentElement.title = title
        label.textContent = match[1]
      }
    }
  }

  let article
  function update() {
    const content = document.querySelector('article.md-content__inner')
    if (!content || content === article) return
    article = content
    overviewLinks()
    positions(article)
    aerodromes(article)
  }
  new MutationObserver(update).observe(document.body, { childList: true, subtree: true })
  update()
})()
