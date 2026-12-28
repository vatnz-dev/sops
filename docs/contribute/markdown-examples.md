---
title: Markdown Examples
---

--8<-- "includes/abbreviations.md"

Switch between **Example** and **Markdown** to see how each item is written. Use the copy button to reuse the Markdown in your draft.

!!! info "Markdown"
    The [Authoring section of the Zensical documentation](https://zensical.org/docs/authoring/markdown/){target=new} covers the full scope of formatting that the platform provides. This page covers only how we use those functions within the SOP project.

## Links and Identifiers

Link to the heading that answers the reader’s question. This example uses a path relative to the Contributing folder. Adjust it if you’re writing in another folder.

=== "Example"

    See [Auckland ground procedures](../aerodromes/Class-C/nzaa.md#ground) or visit [VATNZ](https://vatnz.net/){target=new}.

=== "Markdown"

    ```md
    See [Auckland ground procedures](../aerodromes/Class-C/nzaa.md#ground)
    or visit [VATNZ](https://vatnz.net/){target=new}.
    ```

## Admonitions

Use an admonition to draw attention to an exception. Keep it expanded so the reader can see it immediately. This example uses the [shared Event Only paragraph](draft-a-procedure.md#reuse-a-rule).

=== "Example"

    !!! danger "Important"
        --8<-- "includes/event-only.md"

=== "Markdown"

    ```md
    !!! danger "Important"
        ;--8<-- "includes/event-only.md"
    ```

## Position Tables

Keep the column headings used by neighbouring SOPs. The site recognises `Frequency`, `Login ID` and `Logon ID` and moves them beside the position on small screens.

=== "Example"

    | Position Name | Shortcode | Callsign | Frequency | Login ID | Usage |
    | --- | --- | --- | --- | --- | --- |
    | [Position] | [Code] | [Callsign] | 000.000 | [Login] | Primary |

=== "Markdown"

    ```md
    | Position Name | Shortcode | Callsign | Frequency | Login ID | Usage |
    | --- | --- | --- | --- | --- | --- |
    | [Position] | [Code] | [Callsign] | 000.000 | [Login] | Primary |
    ```

## Radio Calls and Coordination

Show the speaker in bold and the radio message in italics. For coordination, use `coldline` or `hotline` to match the method described in the procedure. Say which method applies in the text as well.

=== "Example"

    **STATION**: *"Radio message"*

    **Coldline**

    <span class="coldline">**TOWER** -> **APPROACH**</span>: "Coordination message"

=== "Markdown"

    ```md
    **STATION**: *"Radio message"*

    **Coldline**

    <span class="coldline">**TOWER** -> **APPROACH**</span>: "Coordination message"
    ```

## Images and Captions

Keep the diagram in the relevant section’s `assets/` folder. Describe the key information in the text, add alternative text to the image and use a caption if the reader needs help interpreting the diagram.

```md
<figure markdown>
  ![Description of the marked area](assets/diagram.png){ width="600" }
  <figcaption>Which boundary or movement the diagram illustrates.</figcaption>
</figure>
```

Check the diagram in both themes. The [writing conventions](writing-conventions.md) cover terminology and notation.
