# ABOUTME: Exercises directory links, shared content and release dates on the built SOPs.
# ABOUTME: Reads the same Markdown, navigation output and search index that a controller sees.
from datetime import datetime
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import json
import re
import unittest

import yaml


site = Path("site")


def metadata(path):
    header = path.read_text(encoding="utf8").split("---", 2)[1]
    return yaml.safe_load(header)


def article(path=""):
    target = site / path / "index.html"
    if not target.is_file():
        return ""
    return re.search(r"<article\b.*?</article>", target.read_text(encoding="utf8"), re.S)[0]


def links(text):
    return [unquote(link).removeprefix("./") for link in re.findall(r'<a [^>]*href="([^"]+)"', text)]


class Site(unittest.TestCase):
    def test_main_navigation(self):
        expected = ["Aerodromes", "Terminal Area", "Enroute", "Oceanic",
                    "Pacific & Antarctica", "Controller Skills", "Changelogs", "Contributing"]
        for route, group in (("", None), ("pacific", expected[4]), ("antarctica/nzfx", expected[4]),
                             ("controller-skills", "Controller Skills"), ("contribute", "Contributing"),
                             ("changelog/historical", "Changelogs")):
            html = (site / route / "index.html").read_text(encoding="utf8")
            tabs = re.search(r'<nav [^>]*class="md-tabs".*?</nav>', html, re.S)[0]
            labels = re.findall(r'class="md-tabs__link">\s*(.*?)\s*</a>', tabs, re.S)
            self.assertEqual([unescape(label) for label in labels], expected, route)
            active = re.search(r'md-tabs__item--active.*?class="md-tabs__link">\s*(.*?)\s*</a>', tabs, re.S)
            self.assertEqual(unescape(active[1]) if active else None, group, route)
            logo = re.search(r'<a href="([^"]*)"[^>]+class="md-header__button md-logo"', html)
            base = "https://local/" + (route + "/" if route else "")
            self.assertEqual(urljoin(base, logo[1]), "https://local/")

    def test_regional_directory(self):
        home = (site / "index.html").read_text(encoding="utf8")
        tabs = re.search(r'<nav [^>]*class="md-tabs".*?</nav>', home, re.S)[0]
        self.assertEqual(links(tabs)[4:6], ["pacific-antarctica/", "controller-skills/"])
        self.assertTrue(links(tabs)[6].startswith("changelog/"))
        self.assertEqual(links(tabs)[7], "contribute/")
        self.assertFalse((site / "resources/index.html").exists())
        directory = article("pacific-antarctica")
        self.assertNotIn(" Overview<span", directory)
        for section in ("pacific", "antarctica"):
            for path in Path("docs", section).glob("*.md"):
                slug = "" if path.stem == "index" else path.stem + "/"
                self.assertIn(f"../{section}/{slug}", links(directory))

    def test_controller_reference(self):
        panel = re.search(r'<nav aria-label="Controller reference".*?</nav>', article(), re.S)
        self.assertIsNotNone(panel)
        choices = metadata(Path("docs/index.md")).get("controller_reference")
        self.assertIsInstance(choices, list)
        self.assertEqual(len(choices), len(set(choices)))
        self.assertEqual(links(panel[0]), [f"{path}/" for path in choices])
        for path in choices:
            self.assertIn(metadata(Path("docs", path + ".md"))["title"], unescape(panel[0]))

    def test_page_labels(self):
        home = (site / "index.html").read_text(encoding="utf8")
        self.assertIn("<title>VATNZ SOPs", home[:4000])
        for release in Path("docs/changelog/oceanic").glob("????/*.md"):
            route = release.relative_to("docs").with_suffix("")
            self.assertIn("Oceanic Changelogs", article(route).split("</h1>")[0])
        self.assertIn("Client Changelogs", article("changelog/2026/2612").split("</h1>")[0])

    def test_search_filters(self):
        items = json.loads((site / "search.json").read_text(encoding="utf8"))["items"]
        matches = [item for item in items if "AKELA" in item["text"]]
        self.assertTrue(any("SOP" in item["tags"] for item in matches))
        self.assertTrue(any("Changelog" in item["tags"] for item in matches))
        for item in items:
            section = item["location"].split("/")[0]
            if section == "changelog":
                self.assertIn("Changelog", item["tags"], item["location"])
                self.assertNotIn("SOP", item["tags"], item["location"])
            elif section in ("aerodromes", "terminal", "enroute", "oceanic", "pacific",
                             "antarctica", "controller-skills"):
                self.assertIn("SOP", item["tags"], item["location"])

    def test_page_contents(self):
        content = article("aerodromes/Class-C/nzaa")
        menu = re.search(r'<details class="page-contents">(.*?)</details>', content, re.S)
        self.assertIsNotNone(menu)
        self.assertIn("#pushback", links(menu[1]))
        for link in links(menu[1]):
            self.assertTrue(f'id="{link[1:]}"' in content, link)
        self.assertNotIn("page-contents", article())
        self.assertNotIn("page-contents", article("aerodromes"))

    def test_aerodrome_groups(self):
        directory = article("aerodromes")
        groups = re.findall(r'<nav aria-label="([^"]+)" class="airport-links">(.*?)</nav>', directory, re.S)
        expected = {
            "Class C": "Class-C",
            "Class D Procedural": "Procedural",
            "Class D": "Class-D",
            "Flight Service (FSS)": "Flight Service",
        }
        self.assertEqual([name for name, _ in groups], list(expected))
        for name, group in groups:
            folder = expected[name]
            pages = Path("docs/aerodromes", folder).glob("*.md")
            self.assertCountEqual(links(group), [f"{folder}/{p.stem}/" for p in pages])
            for href in links(group):
                title = article("aerodromes/" + href).split("</h1>")[0]
                self.assertIn(f"Aerodromes › {name}", unescape(title))
        self.assertIn("Class-D/nzwb/", links(groups[2][1]))
        self.assertIn("Class-D/nzwp/", links(groups[2][1]))

    def test_theme_assets(self):
        page = (site / "index.html").read_text(encoding="utf8")
        for folder, name in (("css", "vatnz.css"), ("js", "article.js"), ("images", "vatnz-ops.png")):
            asset = f"assets/{folder}/{name}"
            self.assertTrue((site / asset).is_file(), asset)
            self.assertTrue(asset in page, asset)
        self.assertFalse((Path("overrides") / "assets").is_dir())

    def test_effective_dates(self):
        panel = re.search(r'<nav [^>]*class="cycle-links".*?</nav>', article(), re.S)
        self.assertIsNotNone(panel)
        expected = []
        for folder, count in [("changelog", 3), ("changelog/oceanic", 1)]:
            dates = []
            for path in Path("docs", folder).glob("????/*.md"):
                title = metadata(path)["title"]
                self.assertRegex(title, r" \(\d{1,2} [A-Z][a-z]{2}\)$", str(path))
                label = title.rsplit(" (", 1)[1].rstrip(")")
                date = datetime.strptime(label + " " + path.parent.name, "%d %b %Y")
                dates.append((date, path.relative_to("docs").with_suffix("").as_posix() + "/"))
            for date, href in sorted(dates, reverse=True)[:count]:
                expected.append(href)
                self.assertTrue(date.strftime("%d %b %Y") in panel[0], str(date))
        self.assertEqual(links(panel[0]), expected)
        self.assertIn("Oceanic", panel[0])

    def test_aerodromes(self):
        content = article("aerodromes")
        self.assertIn('id="aerodrome-map"', content)
        self.assertIn('aria-controls="map-window"', content)
        self.assertIn('id="map-window"', content)
        self.assertIn("Interactive Aerodrome Map", content)
        self.assertIn("This section covers aerodrome", content)
        markers = re.findall(r'<a id="(\w+)-link"', content)
        codes = metadata(Path("docs/aerodromes/index.md"))["markers"]
        self.assertGreater(len(codes), 0)
        self.assertCountEqual(markers, [code.lower() for code in codes])
        for path in Path("docs/aerodromes").glob("*/*.md"):
            href = path.relative_to("docs/aerodromes").with_suffix("").as_posix() + "/"
            self.assertIn(href, links(content))
            if path.stem in markers:
                self.assertEqual(links(content).count(href), 2, href)
            if path.parent.name == "Class-C":
                self.assertIn("aerodromes/" + href, links(article()))

    def test_terminals(self):
        self.assertTrue((site / "terminal/index.html").exists())
        main = (site / "index.html").read_text(encoding="utf8")
        tabs = re.search(r'<nav [^>]*class="md-tabs".*?</nav>', main, re.S)[0]
        self.assertIn("terminal/", links(tabs))
        for path in Path("docs/terminal").glob("*tma.md"):
            self.assertIn(path.stem + "/", links(article("terminal")))

    def test_directory_context(self):
        terminal = article("terminal")
        self.assertFalse('class="md-source-file"' in terminal)
        self.assertTrue('class="md-source-file"' in article("terminal/atma"))
        self.assertLess(terminal.index("<p>"), terminal.index("airport-links"))
        self.assertIn("#aerodrome-map", links(article("aerodromes")))

    def test_titles(self):
        for group in ("aerodromes", "terminal", "enroute"):
            for path in Path("docs", group).rglob("*.md"):
                if path.stem == "index":
                    continue
                route = path.relative_to("docs").with_suffix("")
                body = article(route)
                self.assertEqual(body.count("<h1"), 1, str(path))
                code = metadata(path).get("card", {}).get("code", path.stem.upper())
                self.assertTrue(f'class="identifier">{code}<' in body, str(path))
        items = json.loads((site / "search.json").read_text(encoding="utf8"))["items"]
        self.assertFalse(any(item.get("title") == "Overview" and "#" not in item["location"] for item in items))

    def test_overview_labels(self):
        items = json.loads((site / "search.json").read_text(encoding="utf8"))["items"]
        titles = {item["location"]: item["title"] for item in items}
        for route, section in (
            ("pacific", "Pacific"), ("antarctica", "Antarctica"), ("oceanic", "Oceanic"),
            ("oceanic/nzzo", "Auckland Radio"), ("oceanic/nttt", "Tahiti Radio"),
            ("oceanic/nzcm", "McMurdo Center"), ("controller-skills", "Controller Skills"),
            ("enroute", "Enroute"),
        ):
            with self.subTest(route=route):
                short = "Overview and General Rules" if route == "enroute" else "Overview"
                self.assertEqual(titles[route + "/"], section + " " + short)
                heading = article(route).split("</h1>")[0]
                self.assertIn(f"</span>{short}</span>", heading)
                self.assertIn(section, heading)
                html = (site / route / "index.html").read_text(encoding="utf8")
                active = re.search(r'<a [^>]*class="md-nav__link md-nav__link--active"[^>]*>(.*?)</a>', html, re.S)
                self.assertIsNotNone(active)
                # The native sidebar supplies the full title for the compact label and tooltip.
                self.assertEqual(re.sub(r"<[^>]+>", "", active[1]).strip(), titles[route + "/"])
        self.assertEqual(titles["aerodromes/"], "Aerodrome Directory")
        self.assertEqual(titles["terminal/"], "Terminal Areas")
        self.assertEqual(titles["contribute/"], "Start Contributing")

    def test_shared_admonition(self):
        snippet = Path("includes/event-only.md")
        self.assertTrue(snippet.is_file())
        message = snippet.read_text(encoding="utf8").strip()
        include = re.compile(r'^\s*--8<-- "includes/event-only\.md"', re.M)
        sources = [p for p in Path("docs").rglob("*.md") if include.search(p.read_text(encoding="utf8"))]
        self.assertGreater(len(sources), 1)
        for path in sources:
            if "events" not in path.parts:
                route = path.relative_to("docs").with_suffix("")
                self.assertTrue(message in article(route.parent if path.stem == "index" else route), str(path))

    def test_headings(self):
        for folder in ("aerodromes", "pacific", "controller-skills"):
            for path in Path("docs", folder).rglob("*.md"):
                previous = 1
                for hashes in re.findall(r"^(#+) ", path.read_text(encoding="utf8"), re.M):
                    self.assertIn(len(hashes), range(2, previous + 2), str(path))
                    previous = len(hashes)

    def test_contributing(self):
        home = article("contribute")
        self.assertIn('id="report-a-correction"', home)
        self.assertIn("Report a Correction", home)
        self.assertIn("https://github.com/vatnz-dev/sops/issues/new", links(home))
        self.assertTrue("#airspace-support" in home)
        self.assertTrue("Operations Director" in home)
        pages = Path("docs/contribute").glob("*.md")
        for path in pages:
            if path.stem != "index":
                self.assertEqual(path.stem, metadata(path)["title"].lower().replace(" ", "-"))
        outline = article("contribute/draft-a-procedure")
        self.assertTrue('--8&lt;-- "includes/event-only.md"' in outline)
        self.assertEqual(outline.count('includes/abbreviations.md'), 4)
        examples = article("contribute/markdown-examples")
        self.assertTrue("Admonitions" in examples)
        self.assertTrue(Path("includes/event-only.md").read_text(encoding="utf8").strip() in examples)
        self.assertTrue('--8&lt;-- "includes/event-only.md"' in examples)
        self.assertIn('id="read-the-reference-check"', article("contribute/submit-a-change"))

    def test_contributor_examples(self):
        def code_blocks(path):
            blocks = re.findall(r"<pre\b[^>]*>(.*?)</pre>", article("contribute/" + path), re.S)
            return [unescape(re.sub(r"<[^>]+>", "", block)) for block in blocks]

        examples = code_blocks("draft-a-procedure")
        headers = [block for block in examples if "title:" in block]
        self.assertTrue(headers)
        for block in headers:
            self.assertTrue(block.startswith("---\n"), block)
            self.assertIn("title", yaml.safe_load(block.split("---", 2)[1]))

    def test_preview_commands(self):
        preview = article("contribute/preview-locally")
        commands = unescape(re.sub(r"<[^>]+>", "", preview))
        serve = "uv run --locked zensical serve"
        self.assertEqual(commands.count(serve), 1)
        self.assertLess(commands.index("git switch -c"), commands.index(serve))

    def test_contributor_paths(self):
        home = links(article("contribute"))
        self.assertIn("draft-a-procedure/#creating-a-new-page-or-section", home)
        self.assertIn("preview-locally/#set-up-once", home)
        self.assertIn("submit-a-change/#what-reviewers-need", home)
        setup = article("contribute/preview-locally")
        self.assertIn("../draft-a-procedure/#creating-a-new-page-or-section", links(setup))
        self.assertIn("../submit-a-change/#submit-a-local-edit", links(setup))
        self.assertIn("../#report-a-correction", links(article("contribute/submit-a-change")))

    def test_map_labels(self):
        content = article("aerodromes")
        source = Path("docs/aerodromes/index.md").read_text(encoding="utf8")
        for path in Path("docs/aerodromes").glob("*/*.md"):
            code = path.stem
            if f'id="{code}-link"' not in content:
                continue
            title = metadata(path)["title"]
            self.assertTrue(f'aria-label="{title}"' in unescape(content), code)
            self.assertTrue(f'id="{code}-card"' in content, code)
            self.assertFalse(f'href="{path.parent.name}/{code}/"' in source, code)

    def test_destinations(self):
        pages = {p: p.read_text(encoding="utf8") for p in site.rglob("index.html")}
        self.assertTrue(pages)
        anchors = {p: set(re.findall(r' id="([^"]+)"', s)) for p, s in pages.items()}
        for path, html in pages.items():
            base = "http://local/" + path.relative_to(site).as_posix()
            for link in links(html):
                address = urlsplit(urljoin(base, link))
                if address.netloc != "local":
                    continue
                target = site / unquote(address.path[1:])
                if address.path.endswith("/"):
                    target = target / "index.html"
                self.assertTrue(target.is_file(), f"{path} {link}")
                if address.fragment and target in anchors:
                    self.assertIn(unquote(address.fragment), anchors[target], f"{path} {link}")


if __name__ == "__main__":
    unittest.main()
