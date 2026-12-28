---
title: Preview Locally
---

--8<-- "includes/abbreviations.md"

Use a local preview to check the layout, links and navigation as you write. For a small edit, you can [work in your browser](submit-a-change.md#edit-on-github). You can also [send a draft to Operations](index.md#report-a-correction) without installing anything.

## Set Up Once

Install [Git](https://git-scm.com/downloads){target=new} and [uv](https://docs.astral.sh/uv/getting-started/installation/){target=new}. You can use any code editor. We recommend VS Code.

1. [Fork the SOPs repository](https://github.com/vatnz-dev/sops/fork){target=new} to create your own copy on GitHub.
2. On your fork, select **Code** and copy the HTTPS address.
3. Open a terminal in the folder where you keep projects. Replace `YOUR-USERNAME` in the example with your GitHub username, or use the address you just copied.

```sh
git clone https://github.com/YOUR-USERNAME/sops.git
cd sops
uv sync --locked
```

`uv sync --locked` installs the versions of Zensical and its dependencies recorded in `uv.lock`. Run the remaining commands from the `sops` folder, which contains `mkdocs.yml`.

## Make Your Changes

Create a separate Git branch from an up-to-date copy of `main`. Choose a name that describes your change, then start the preview.

```sh
git switch -c clarify-ground-procedures
uv run --locked zensical serve
```

Open [the local preview](http://localhost:8000/) or use the address printed in the terminal. Find the relevant file in `docs/` or [copy an outline](draft-a-procedure.md#creating-a-new-page-or-section). Save your work and check the result in the browser.

- Can you reach the page from the sidebar and follow its links?
- Can you read the tables on a narrow screen and the diagrams in both themes?
- If you changed shared text, does it still make sense on every page that uses it?

Press **Ctrl+C** in the terminal to stop the preview before running the checks below.

## Check a Submission

The pull request runs these checks automatically. To run the production build and link checks yourself, use the following commands.

```sh
uv run --locked zensical build --clean --strict -f production.yml
uv run --locked python tests/site.py
```

If a check fails, look for the first file and line it names. Share the message with Operations if you get stuck. When you’re ready, [submit your change](submit-a-change.md#submit-a-local-edit).
