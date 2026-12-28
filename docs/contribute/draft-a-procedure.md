---
title: Draft a Procedure
---

--8<-- "includes/abbreviations.md"

Start with the decision a controller has to make. If it changes one paragraph, send the proposed wording with a link to that paragraph. For a new procedure, talk it through with Operations first.

## From a Note to an Instruction

Statements like “Coordinate as required” leave the reader guessing. Try filling in the gaps in this sentence.

> When [condition applies], [position] checks [detail] with [other position] before [action].

If the action changes when a position is offline, put that exception next to the instruction. Leave a question for Operations if you don’t know the answer.

## Creating a New Page or Section

Choose the closest example and keep only the headings you need. Plain text is fine if you’re sending a draft to Operations. If you’re editing an existing page, keep its title and copy only the relevant sections.

=== "Aerodrome"

    See [Auckland](../aerodromes/Class-C/nzaa.md) for a page split by control position or [Hamilton](../aerodromes/Class-D/nzhn.md) for a shorter layout.

    ```md
    ---
    title: "[ICAO] - [Aerodrome name]"
    ---

    ;--8<-- "includes/abbreviations.md"

    ## Positions

    [List the positions and when each is staffed.]

    ## Airspace

    [Describe the area of responsibility and its limits.]

    ## Control Positions

    ### Ground

    [Describe local ground movements and restrictions.]

    ### Tower

    [Describe departures, arrivals and runway-specific exceptions.]

    ## Coordination

    [Who contacts whom, when and with what information?]
    ```

=== "Terminal Area"

    See [Auckland Terminal Area](../terminal/atma.md). Link to the aerodrome procedure when the tower owns the detail.

    ```md
    ---
    title: "[Name] Terminal Area"
    ---

    ;--8<-- "includes/abbreviations.md"

    ## Positions

    [List positions, splits and responsibilities.]

    ## Airspace

    [Describe the limits and transfer of control points.]

    ## Departures

    [What changes by runway, route or aircraft type?]

    ## Arrivals

    [Describe sequencing, restrictions and handoff to Tower.]

    ## Coordination

    [Group agreements by adjacent position.]
    ```

=== "Enroute"

    See [Oceanic Radar](../enroute/OCR.md) for an example organised by neighbouring sector.

    ```md
    ---
    title: "[Sector name] ([CODE])"
    ---

    ;--8<-- "includes/abbreviations.md"

    ## Positions

    [List the sector, shortcode, callsign, frequency and login ID.]

    ## Airspace

    [Describe lateral and vertical limits.]

    ## Sector Responsibilities

    [What does this sector cover when adjacent positions are offline?]

    ## Coordination

    ### [Adjacent position]

    [Describe the transfer point, conditions and any exceptions.]
    ```

=== "Oceanic"

    Keep positions and airspace in the [overview](../oceanic/nzzo/index.md). Use the [procedures page](../oceanic/nzzo/procedures.md) for tasks such as position reporting and transfers.

    ```md
    ---
    title: Procedures
    ---

    ;--8<-- "includes/abbreviations.md"

    ## Methods of Communication

    [Which methods are available on the network?]

    ## Position Reports

    [When is a report needed and what information does it contain?]

    ## Transfer of Control

    [Describe the boundary, who initiates the transfer and when.]

    ## Coordination

    [Include agreements specific to neighbouring units.]
    ```

## Reuse a Rule

If another SOP already explains a task, link directly to that section. If the same wording needs to appear on several pages, put it in a shared Markdown file so you can maintain it in one place. Keep local exceptions on the page where they apply.

For example, each Event Only table can display the same restriction with these two lines.

```md
!!! danger "Important"
    ;--8<-- "includes/event-only.md"
```

The four spaces before `--8<--` keep the shared paragraph inside the admonition. Zensical inserts the contents of `includes/event-only.md` when it builds each page. To change the restriction everywhere, edit that file once and check the pages that include it. [See the rendered example](markdown-examples.md#admonitions).

## Page Titles and Navigation

The block between the two lines of dashes is called *front matter*. It sets the page title and any other metadata. Start it on the first line of the file, without indentation.

```markdown
---
title: "[ICAO] - [Aerodrome name]"
---
```

- **Aerodromes** use a title such as `NZAA - Auckland`. The directory, map labels and homepage Class C links all use that title.
- **Terminal and Enroute** pages take their codes from the filename. Follow the case used in that folder, such as `atma.md` or `OCR.md`.
- **Oceanic** pages sit in a folder named for the unit, such as `docs/oceanic/nzzo/`. Use `index.md` for the overview.

Zensical adds the page title automatically, so start your section headings with `##`.

Most pages only need a title. To override the label or code on a title card, use `card.section` or `card.code`. These fields only affect the card.

When adding a page, check the folder’s `.pages` file. The `nav` list sets the sidebar order. A wildcard such as `- "*"` includes unlisted pages automatically. To put a page in a particular spot, list its filename there. If you create a folder, check its parent’s `.pages` file too.

[Preview the page](preview-locally.md) or [send your draft to Operations](index.md#report-a-correction).
