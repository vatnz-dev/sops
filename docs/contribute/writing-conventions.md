---
title: Writing Conventions
---

--8<-- "includes/abbreviations.md"

Write for someone scanning the SOPs during a session. Put the condition first, name the position responsible and describe the action. Keep exceptions close to the rule.

## Choose the Right Verb

- **Must** means the action is mandatory.
- **Should** means the action is recommended.
- **May** means the controller can choose whether to take the action.

Changing “should” to “must” changes what the controller is required to do. If you’re unsure of the intent, check with Operations.

## Name the Task and the Position

“Track shortening on STARs” tells the reader what the section covers. “Short STARs” could mean a different set of procedures.

Use the recognised abbreviation for a control position. Only abbreviations defined in `includes/abbreviations.md` get a tooltip showing the full name. When several positions appear together, **bold** names can help readers follow the exchange.

## Levels, Fixes and Frequencies

| Item                     | How to write it                                                |
| ------------------------ | -------------------------------------------------------------- |
| Altitude or flight level | Use `A060` for an altitude or `FL160` for a flight level.      |
| IFR fixes                | Use uppercase letters in backticks, such as `UMAGA`.           |
| Visual reporting point   | Use the published name in backticks, such as `Kaituna Bridge`. |
| VHF frequency            | Include all three decimal places, such as `129.400`.           |
| HF and VHF together      | Label both, for example `8.832` (HF) and `123.900` (VHF).      |

## SIDs and STARs

The `1` in `DAVEE 1A` is the revision number and can change from cycle to cycle. In an SOP, leave a space between the fix and the designator to help controllers distinguish procedures at a glance.

| Where the name appears                                 | How to write it |
| ------------------------------------------------------ | --------------- |
| Standing SOP instruction that applies across revisions | `DAVEE #A`      |
| SOP instruction specific to one revision               | `DAVEE 1A`      |
| Client changelog                                       | `DAVEE1A`       |

In a changelog bullet, put the full identifier in backticks without a space so the [reference check](submit-a-change.md#read-the-reference-check) can find it. 

## Radio Calls and Coordination

Include an example of a radio exchange when it helps explain an unusual situation. Describe who calls whom, what triggers the call and what information to pass. Use the coordination method specified in the procedure.

[Markdown examples](markdown-examples.md#radio-calls-and-coordination) show how to format the speaker, message and coordination method.
