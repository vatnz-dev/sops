# VATNZ SOPs Refresh Project

[![ci](https://github.com/vatnz-dev/sops/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vatnz-dev/sops/actions/workflows/ci.yml)
[![wakatime](https://wakatime.com/badge/user/aee2c50b-3ced-4d92-a929-de0362daeb37/project/f9b51418-4a41-46c9-ae52-5b5b8a9600a9.svg)](https://wakatime.com/badge/user/aee2c50b-3ced-4d92-a929-de0362daeb37/project/f9b51418-4a41-46c9-ae52-5b5b8a9600a9.svg)

The VATNZ SOPs Refresh Project is an open-source collaborative project allowing members of the VATNZ community to work together to create high-quality SOPs for the virtual New Zealand FIR.

## Contributing

Any VATNZ member can [contribute to the SOPs](https://sops.vatnz.net/contribute/). [Open an issue](https://github.com/vatnz-dev/sops/issues/new), post in **#airspace-support** on the [VATNZ Discord](https://vatnz.net/discord) or send a draft to the Operations Team.

Small corrections can go straight to a pull request. Discuss substantive procedure changes with Operations before drafting. Every change goes through pull request review and requires the Operations Director's approval before publication.

## Getting Started

1. **Install `uv`** (if you don't have it):
   - Mac/Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

2. **Set up the project**:
   ```bash
   uv sync
   ```

3. **Run Zensical locally**:
   ```bash
   uv run zensical serve
   ```

## Build and Deployment

Zensical reads `mkdocs.yml` for local previews. The production configuration inherits it and enables social cards. Run the same check as CI from the repository root:

```bash
uv run --locked zensical build --clean --strict -f production.yml
```

After building, run `uv run --locked python tests/site.py` to check the generated pages, links and search index. For theme changes, the optional Chromium checks exercise the mobile tables, map, contents menu and search. Install the browser once, then run the tests against `site/`.

```bash
uv run --no-project --with playwright==1.58.0 playwright install chromium
uv run --no-project --with playwright==1.58.0 python tests/browser.py
```

GitHub Actions checks pull requests and publishes the contents of `site/` on pushes to `main`. The repository's Pages publishing source must be set to **GitHub Actions**. A full checkout provides the Git history used for page revision dates.

Because of this, all changes should be made as a Pull Request. This also ensures - 
  * That everybody has visibility of what you're working on, and can provide commit-by-commit commenting and review.
  * A much better method of version control, as most PR's will be squashed and merged into `main`.

## Shared content

| Change | Where to edit | What follows automatically |
| --- | --- | --- |
| Aerodrome name | The page’s `title` in the form `NZAA - Auckland` | Sidebar, title card, directory, map label and Class C shortcut |
| Aerodrome location on the map | `markers` in `docs/aerodromes/index.md` | The marker and its popup use the same horizontal and vertical percentages |
| Terminal area or enroute sector | Page title and existing file path | The card uses the filename for its code. The Terminal Area directory follows its navigation order |
| Controller Reference | `controller_reference` in `docs/index.md` | The homepage uses the listed pages in order and takes each label from the page title |
| Release | A cycle page under `docs/changelog/YYYY/` or `docs/changelog/oceanic/YYYY/` | The home page shows the latest three domestic releases and one Oceanic release |
| Event Only wording | [Shared paragraph](includes/event-only.md) | Each including page keeps its own admonition title and receives the same paragraph |

The normal Zensical build reads the navigation and page front matter. Use the standard `Cycle 2612 (26 Nov)` or `WorldFlight (30 Oct)` title format. The day and month are the effective date, with the year supplied by the parent directory. Same-day revisions sort by descending filename, so a suffixed revision comes first. Editing older wording leaves the date order alone.

Use [the writing guide](docs/contribute/draft-a-procedure.md) for the snippet syntax and optional card fields. Keep local exceptions with their procedure. The generated terminal directory has no revision timestamp of its own. Each terminal SOP displays its own revision date.

To change the homepage shortcuts, edit the ordered list under `controller_reference` in [the homepage front matter](docs/index.md). Use a page path relative to `docs/`, omitting the `.md` suffix, for example `controller-skills/separation`. Adding a page to the sidebar does not add it to this list.

## Site files

- `docs/assets/css/`, `docs/assets/js/` and `docs/assets/images/` hold the shared VATNZ theme files. Each SOP section keeps its own diagrams in a nearby `assets/` folder.
- `overrides/` contains Zensical templates. `includes/` contains shared Markdown.
- `scripts/` contains Python tools used locally and by CI. Files there stay outside the published site.

## Check changelog references

On pull requests, CI checks each added or modified domestic and Oceanic cycle page against the operational SOPs and their shared snippets. To check a release locally, run

```sh
uv run --locked python scripts/references.py docs/changelog/2026/2612.md
```

The checker reads backticked identifiers in changelog bullets. It matches whole identifiers and recognises a numbered procedure such as `MIPAK5C` written as `MIPAK #C`. Review each warning in context. A match can remain valid across revisions. Check diagrams, prose, runway-specific approaches and non-standard names separately even when there are no warnings.

To run the workflow checks locally, run the reference tests, build the site, then check the rendered pages.

```sh
uv run --locked python -m unittest discover -s tests
uv run --locked zensical build --clean --strict -f production.yml
uv run --locked python tests/site.py
```

## Project Control

The owner for this project is the Operations Director. Members of the Operations Team are also able to review PR's.
