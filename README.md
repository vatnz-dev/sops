# VATNZ SOPs Refresh Project

[![ci](https://github.com/vatnz-dev/sops/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vatnz-dev/sops/actions/workflows/ci.yml)
[![wakatime](https://wakatime.com/badge/user/aee2c50b-3ced-4d92-a929-de0362daeb37/project/f9b51418-4a41-46c9-ae52-5b5b8a9600a9.svg)](https://wakatime.com/badge/user/aee2c50b-3ced-4d92-a929-de0362daeb37/project/f9b51418-4a41-46c9-ae52-5b5b8a9600a9.svg)

The VATNZ SOPs Refresh Project is an open-source collaborative project allowing members of the VATNZ community to work together to create high-quality SOPs for the virtual New Zealand FIR.

## Contributing

Contribution guidelines can be found within the project under [Assist Us](https://sops.vatnz.net/contribute/). 

**Before contributing** you should liaise with the VATNZ Operations Team to ascertain whether that particular SOP is needed. There is a fine-line between enabling a realistic service, and making our SOPs easy to navigate and understand.

A specific channel for SOP development discussion exists on the VATNZ Discord. Please message the Operations Director to gain access to this channel.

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

GitHub Actions checks pull requests and publishes the contents of `site/` on pushes to `main`. The repository's Pages publishing source must be set to **GitHub Actions**. A full checkout provides the Git history used for page revision dates.

Because of this, all changes should be made as a Pull Request. This also ensures - 
  * That everybody has visibility of what you're working on, and can provide commit-by-commit commenting and review.
  * A much better method of version control, as most PR's will be squashed and merged into `main`.

## Project Control

The owner for this project is the Operations Director. Members of the Operations Team are also able to review PR's.