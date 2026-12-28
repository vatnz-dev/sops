// ABOUTME: Adds the parent aerodrome to runway matches in the search dialog.
// ABOUTME: Uses the heading hierarchy from the published search index.
;(() => {
  const base = new URL('../../', document.currentScript.src)

  async function runwayParents() {
    const response = await fetch(new URL('search.json', base), { cache: 'force-cache' })
    const { items } = await response.json()
    const parents = new Map()
    let airport
    for (const item of items) {
      if (!item.location.startsWith('changelog/')) continue
      if (airport && item.level <= airport.level) airport = null
      if (/^[A-Z]{4}: /.test(item.title)) airport = item
      if (airport && /^RWY\b/.test(item.title)) {
        parents.set(new URL(item.location, base).href, airport.title)
      }
    }
    return parents
  }

  function watchResults() {
    const dialog = Array.from(document.body.children, (node) => node.shadowRoot)
      .find((root) => root?.querySelector('input[name="search"]'))?.querySelector('dialog')
    if (!dialog) return
    let parents
    async function labelRunways() {
      const results = dialog.querySelectorAll('a[role="option"][href*="#rwy-"]')
      if (!results.length) return
      parents ??= runwayParents().catch(() => new Map())
      const labels = await parents
      for (const result of results) {
        const url = new URL(result.href)
        url.search = ''
        const airport = labels.get(url.href)
        const heading = result.querySelector('h2')
        if (!airport || !heading || heading.textContent.startsWith(airport)) continue
        heading.prepend(airport + ' · ')
      }
    }
    new MutationObserver(labelRunways).observe(dialog, { childList: true, subtree: true })
    labelRunways()
  }

  window.addEventListener('load', watchResults)
})()
