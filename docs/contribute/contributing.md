---
  title: Setting Up
---

--8<-- "includes/abbreviations.md"

!!! tip
    If you have any questions about setting up your development environment for these SOPs, or you get stuck - feel free to reach out to the Operations Team.

## Requirements

To contribute, you'll need the following -

* A basic code editor or IDE.
    * We recommend [Visual Studio Code](https://code.visualstudio.com/){target=blank}, with a Markdown helper plugin.
* A GitHub account, and a local Git environment - [GitHub Quickstart](https://docs.github.com/en/get-started/quickstart){ target=_blank }
* [uv](https://docs.astral.sh/uv/){ target=_blank } - the tool we use to manage Python and our project dependencies.

Install `uv` with the command for your platform:

``` py title="Windows - Run in PowerShell"
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

``` py title="macOS / Linux - Run in Terminal"
  curl -LsSf https://astral.sh/uv/install.sh | sh
```

!!! info "You don't need to install Python"
    The project pins its Python version in the `.python-version` file. `uv` reads that file and downloads the correct version (currently 3.12) for you, so there's no need to install Python separately.

!!! tip "Using mise"
    If you already use [mise](https://mise.jdx.dev/){ target=_blank }, run `mise install` in the repository folder instead. Our `mise.toml` provisions Python 3.12, `uv`, and the project's virtual environment for you. Then carry on from `uv sync` below.


## Lets do it!

* Fork and clone the [:fontawesome-brands-github:{: .github } -  **SOPs Project**](https://github.com/vatnz-dev/sops){target=new} - [Guide](https://docs.github.com/en/get-started/quickstart/fork-a-repo){target=new}
* Open a command line terminal, `cd` into the cloned repository folder, and install the project:

``` py title="Run in Command Line / Terminal"
  uv sync
```

This creates a `.venv` folder inside the repository and installs the exact package versions recorded in `uv.lock` - so everybody is working with an identical set of dependencies. Our package list lives in `pyproject.toml`, and you should never need to install anything by hand.

* Start the Zensical preview server:

``` sh title="Run in Command Line / Terminal"
  uv run zensical serve
```

Open [localhost:8000](http://localhost:8000/) to view the site. Zensical rebuilds affected pages as you edit them. Press `Ctrl+C` in the terminal to stop the server.

!!! tip "Why `uv run`?"
    This runs Zensical in the project's virtual environment and syncs dependencies with `uv.lock` before starting.

## Social Cards

Zensical generates social cards for link previews during the production build. The default preview uses `mkdocs.yml` and skips card generation. To check the cards locally, run the same build as CI from the repository root:

``` sh
uv run --locked zensical build --clean --strict -f production.yml
```

`production.yml` inherits the site settings from `mkdocs.yml` and enables cards for pages outside the contributor guide. The generated images are in `site/assets/images/social/`.
