---
title: Submit a Change
---

--8<-- "includes/abbreviations.md"

A pull request (PR) lets others read and discuss your proposed wording before it goes live. If you’d rather [send a note or draft to Operations](index.md#report-a-correction), they can prepare the PR for you.

## Edit on GitHub

For a small correction, you can make the whole change in a browser.

1. Sign in to GitHub and [find the page in the docs folder](https://github.com/vatnz-dev/sops/tree/main/docs){target=new}. For example, the Auckland aerodrome page is `docs/aerodromes/Class-C/nzaa.md`.
2. Choose **Edit this file**. If GitHub asks you to fork the repository, follow the prompt to create your own copy.
3. Edit the relevant lines. Check the diff for unintended changes. GitHub’s preview won’t show all of the site’s formatting.
4. Save the edit on a separate branch and open a pull request into `vatnz-dev/sops` on `main`.

## Submit a Local Edit

If you [worked locally](preview-locally.md), check the preview and commit the relevant files on your branch. Push the branch to your fork and [open a pull request](https://github.com/vatnz-dev/sops/compare){target=new}. Select `vatnz-dev/sops` and `main` as the destination, then your fork and branch as the source.

## What Reviewers Need

Name the position and the change in the title. For a typo, one sentence is enough. For a procedure, explain what prompted the change, what you checked and where you’d like a second opinion.

!!! example "Review notes for a procedure"
    “The tower and terminal pages describe the same handoff differently. I’ve linked both to the agreed wording. Could someone from Operations check whether the event exception still applies?”

Where available, include supporting references such as charts or previous discussions. If your proposal is based on observations or assumptions, explain what you observed and how you reached your conclusion so Operations can assess it.

GitHub issues and pull requests are public. Keep private material out of them. If you’re unsure what you can share, message the Operations Team directly.

## Read the Reference Check

When a PR adds or changes a domestic or Oceanic cycle, the **Flag SOP references to changed cycles** check reads identifiers in backticks from changelog bullets. It looks for matches in SOPs and shared text. Its warnings are advisory. A match doesn’t block the PR or edit a procedure.

!!! example "A numbered procedure and a standing instruction"
    [Cycle 2612](../changelog/2026/2612.md#nzdn-dunedin) lists `MIPAK5C`. The [Dunedin arrivals section](../aerodromes/Procedural/nzdn.md#arrivals) uses `MIPAK #C` for Runway 03. The checker flags the match because `#` stands for the revision number.

    Check the runway, the designator and what actually changed. If the instruction still applies across revisions, keep `#C` and mention the check in the PR. If the controller’s action changes, flag it for Operations and update the affected text once agreed.

## After Submission

Reply to questions on the PR and make any further edits on the same branch. 
