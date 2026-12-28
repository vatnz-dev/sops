// ABOUTME: Identifies position columns by their headings and separates aerodrome entries.
// ABOUTME: Applies the same article styling after instant navigation.
;(() => {
  const mobile = window.matchMedia('(max-width: 45em)')
  const layouts = []
  mobile.addEventListener('change', () => layouts.forEach((layout) => layout()))

  function positions(article) {
    layouts.length = 0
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
      const priority = [0, headers.indexOf('Frequency')]
      const login = headers.findIndex((name) => name === 'Login ID' || name === 'Logon ID')
      if (login !== -1) priority.push(login)
      if (priority.every((column, i) => column === i)) continue
      const order = [...new Set([...priority, ...headers.keys()])]
      const rows = Array.from(table.rows, (row) => [row, [...row.cells]])
      if (rows.some(([, cells]) => cells.length !== headers.length)) continue
      const layout = () => {
        for (const [row, cells] of rows) {
          row.append(...(mobile.matches ? order.map((i) => cells[i]) : cells))
        }
      }
      layouts.push(layout)
      if (mobile.matches) layout()
    }
  }

  function aerodromes(article) {
    const title = article.querySelector('[data-family="changes"]')
    if (!title) return
    const group = title.querySelector('.section-group')
    const release = group.nextSibling.textContent.trim()
    let airport
    for (const heading of article.querySelectorAll('h2, h3, h4, h5')) {
      if (airport && heading.tagName <= airport.tagName) airport = null
      if (airport && /^RWY\b/.test(heading.textContent)) {
        const context = document.createElement('span')
        context.className = 'runway-context'
        context.textContent = `${group.textContent} · ${release} · ${airport.textContent}`
        heading.prepend(context)
      }
      const match = heading.textContent.match(/^([A-Z]{4}):\s+(.+)$/)
      if (!match) continue
      airport = heading
      if (heading.tagName !== 'H3') continue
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

  function aerodromeMap(map) {
    const button = map.querySelector('button')
    const viewport = map.querySelector('#map-window')
    const image = map.querySelector('.map-image')
    function zoom(x, y) {
      viewport.classList.add('zoomed')
      button.textContent = 'Show full map'
      viewport.scrollLeft = x * image.offsetWidth - viewport.clientWidth / 2
      viewport.scrollTop = y * image.offsetHeight - viewport.clientHeight / 2
    }
    button.addEventListener('click', () => {
      if (viewport.classList.contains('zoomed')) {
        viewport.classList.remove('zoomed')
        button.textContent = 'Zoom in'
      } else {
        const marker = image.querySelector('.map-hotspots a')
        zoom(marker.offsetLeft / image.offsetWidth, marker.offsetTop / image.offsetHeight)
      }
    })
    image.addEventListener('click', (event) => {
      if (viewport.classList.contains('zoomed') || !event.detail) return
      if (event.target.closest('a')) return
      const bounds = image.getBoundingClientRect()
      zoom((event.clientX - bounds.left) / bounds.width, (event.clientY - bounds.top) / bounds.height)
    })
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
    const map = article.querySelector('#aerodrome-map')
    if (map) aerodromeMap(map)
    const contents = article.querySelector('.page-contents')
    contents?.addEventListener('click', (event) => {
      if (event.target.closest('a')) contents.open = false
    })
    overviewLinks()
    positions(article)
    aerodromes(article)
  }
  new MutationObserver(update).observe(document.body, { childList: true, subtree: true })
  update()
})()
