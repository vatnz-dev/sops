# ABOUTME: Checks controller workflows in Chromium against the built SOPs.
# ABOUTME: Serves site/ on loopback only for the duration of the tests.
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import unittest

from playwright.sync_api import expect, sync_playwright


class SiteHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory="site", **kwargs)

    def log_request(self, code="-", size="-"):
        if int(code) >= 400:
            super().log_request(code, size)


class Browser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server = ThreadingHTTPServer(("127.0.0.1", 0), SiteHandler)
        cls.addClassCleanup(server.server_close)
        Thread(target=server.serve_forever, daemon=True).start()
        cls.addClassCleanup(server.shutdown)
        cls.base = f"http://127.0.0.1:{server.server_port}"
        playwright = cls.enterClassContext(sync_playwright())
        cls.browser = playwright.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.page = self.browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
        self.addCleanup(self.page.close)

    def tearDown(self):
        self.assertEqual(self.page.page_errors(), [])

    def test_positions(self):
        for path in ("/aerodromes/Class-C/nzaa/", "/oceanic/", "/controller-skills/client-guides/euroscope-setup/"):
            self.page.goto(self.base + path)
            tables = self.page.locator("table[data-positions]")
            self.assertGreater(tables.count(), 0)
            for width in (320, 375, 390, 430):
                self.page.set_viewport_size({"width": width, "height": 844})
                for table in tables.all():
                    with self.subTest(path=path, width=width):
                        expect(table.locator("th").nth(1)).to_have_text("Frequency")
                        self.assertTrue(table.evaluate("""table => {
                            const view = table.closest('.md-typeset__scrollwrap')
                            const right = view.getBoundingClientRect().right
                            const available = view.clientWidth - table.rows[0].cells[0].offsetWidth
                            const frequency = table.rows[0].cells[1]
                            const label = document.createRange()
                            label.selectNodeContents(frequency)
                            if (label.getClientRects().length !== 1) return false
                            return [...table.rows].every(row =>
                                row.cells[1].getBoundingClientRect().right <= right &&
                                [...row.cells].slice(1).every(cell =>
                                    cell.offsetWidth <= available && cell.scrollWidth <= cell.clientWidth))
                        }"""))
            self.page.set_viewport_size({"width": 1280, "height": 844})
            if path.endswith("/nzaa/"):
                expect(tables.first.locator("th")).to_have_text(
                    ["Position Name", "Shortcode", "Callsign", "Frequency", "Login ID", "Usage"])

    def test_procedure_outlines(self):
        self.page.set_viewport_size({"width": 320, "height": 844})
        self.page.goto(self.base + "/contribute/draft-a-procedure/")
        tabs = self.page.locator("article .tabbed-labels")
        self.assertLessEqual(tabs.bounding_box()["width"], self.page.locator("body").bounding_box()["width"])
        for name in ("Aerodrome", "Terminal Area", "Enroute", "Oceanic"):
            tabs.get_by_text(name, exact=True).click()
            block = self.page.locator("article .tabbed-block:visible")
            expect(block.locator("pre code")).to_contain_text('--8<-- "includes/abbreviations.md"')
            expect(block.locator(".md-code__button")).to_have_count(1)

    def test_map_and_contents(self):
        self.page.goto(self.base + "/aerodromes/")
        self.page.locator(".map-shortcut").click()
        marker = self.page.locator("#nzaa-link")
        marker.scroll_into_view_if_needed()
        box = marker.bounding_box()
        self.page.touchscreen.tap(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        expect(self.page.get_by_role("button", name="Show full map")).to_be_visible()
        expect(marker).to_be_in_viewport(ratio=1)
        self.assertGreaterEqual(marker.bounding_box()["width"], 24)
        marker.tap()
        expect(self.page.locator("h1")).to_contain_text("Auckland")
        self.page.locator(".page-contents summary").click()
        self.page.locator('.page-contents a[href$="#pushback"]').click()
        target = self.page.locator("#pushback:target")
        expect(target).to_be_in_viewport()
        self.assertGreaterEqual(target.bounding_box()["y"], self.page.locator("header").first.bounding_box()["height"])

    def search(self):
        self.page.goto(self.base)
        self.page.keyboard.press("Control+k")
        self.page.locator('input[name="search"]').fill("AKELA")
        return self.page.locator('dialog [role="option"]')

    def test_runway_result(self):
        results = self.search()
        expect(results.first.locator("h2")).to_have_text("NZAA: Auckland · RWY 05R")
        self.page.keyboard.press("Enter")
        target = self.page.locator("#rwy-05r:target")
        expect(target).to_be_in_viewport()
        expect(target).to_contain_text("NZAA Auckland")
        expect(target).to_contain_text("Client Changelogs · Cycle 2612 (26 Nov)")

    def test_sop_filter(self):
        results = self.search()
        filters = self.page.get_by_role("button", name="Filters")
        filters.click()
        self.page.locator("dialog button").filter(has_text="SOP").click()
        filters.click()
        expect(results).to_have_count(1)
        results.first.click()
        expect(self.page.locator("#sid-assignment:target")).to_be_in_viewport()


if __name__ == "__main__":
    unittest.main()
