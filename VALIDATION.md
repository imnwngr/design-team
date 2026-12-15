# Validation

## Repeatable package check

Run `./scripts/Test-Package.ps1` from the checkout. It checks required files, relative Markdown links, PowerShell syntax and thirteen distinct upstream skill links pinned to full commit IDs.

Run `./scripts/Test-PythonDetection.ps1` for offline regression checks. It is also run by package validation and requires an available Python 3.7+ interpreter, PowerShell and Git, but no additional test framework. It probes the real interpreter, then uses temporary executable fixtures and isolated command discovery to cover selection order, broken Store aliases, launch errors, invalid probe output, multiple applications with the same name, missing interpreters, rejection of Python 3.6 through the real probe, spaced paths and `py -3` argument preservation. It exercises both installer branches, preview behavior, the `IncludeUpstream` alias, overwrite refusal and coordinator-only installation. Upstream execution is simulated during installation checks; no repositories are downloaded and no global skills are changed.

## Python detection fix, 2026-12-15

- Replaced discovery-only Python selection and the local duplicate-`python` workaround with execution-based Python 3.7+ detection: `python`, `python3`, then `py -3`. Both upstream invocation paths preserve the selected executable and launcher arguments.
- On Windows with PowerShell 7.5.4 and Python 3.15.2, the package check and all 16 offline regression checks passed. The actual default-destination `-InstallAllSkills -WhatIf` preview listed all 13 pinned repositories successfully. Before/after snapshots matched all 4,535 global skill file hashes and the count of 229 skill directories.
- Linux and macOS compatibility relies on portable PowerShell command discovery, argument splatting and Python standard-library probing; this session has no Linux or macOS runtime verification. Windows PowerShell 5.1 execution was attempted but blocked by its script execution policy. No policy or system settings were changed.
- The real `-InstallAllSkills -WhatIf` preview reads the local catalog only. Full upstream downloads and third-party workflow execution are outside this offline regression check.

## Behavioral acceptance briefs

| Input | Expected decision and evidence |
|---|---|
| Review an existing mobile checkout whose address input has a placeholder but no label. Source access only. | Choose the interface accessibility and writing methods. Inspect the actual markup, report the missing persistent label, leave source intact and identify browser checks still needed. Conversion impact requires separate evidence. |
| Plan a booking landing page with brand tokens and an existing booking route. Plan only. | Reuse the brand and route, consider Hallmark for page composition and Anti-slop for the eventual UI pass. Specify phone and desktop booking checks. Deliver the plan in chat and stop. |
| Draw a documented approval decision with approve and reject outcomes as a standalone diagram. | Select Diagram Design. Trace request to decision and both outcomes. Check label readability and arrow direction at delivery size. A diagram brief alone calls for no website or motion pipeline. |

The coordinator can apply a pinned method from its documentation. Running an upstream helper requires a compatible local checkout, runtime and permission for the requested operation. Native integration of all thirteen repositories remains unverified.

## Optional upstream installation, 2026-12-05

- On Linux with PowerShell 7, Python 3 and Git, installed the coordinator and 57 skill directories from all 13 pinned repositories into a temporary skills folder. This checks file installation, not automatic discovery in Codex or execution of the upstream workflows.
- Checked both preview modes leave the destination absent and the default installer refuses to overwrite an existing coordinator. The full installer reports existing skills and skips them without checking their versions.

## Catalog update

- Reviewed the Unslop Anything skill at the pinned revision and added its routing guidance. Native execution remains unverified.

## Local verification, 2026-11-18

- Read the public skill entry for each of the twelve full commit IDs in the catalog. The package check passed for file structure, local links, PowerShell parsing and pin uniqueness.
- Exercised the installer against a new temporary destination. Preview left the destination absent, installed files matched their sources by SHA-256 and a second invocation refused to overwrite them.
- Parsed skill frontmatter and UI metadata with an installed YAML parser and checked the skill name, description, display name, prompt and short description. The skill-creator Python validator could not start because its interpreter lacked PyYAML.
- Walked through the booking brief in plan mode. Retain the supplied studio tokens, compose the page around booking with Hallmark guidance, point the primary action at the existing booking route, and select Anti-slop for the eventual mobile and keyboard pass. The deliverable at this stage is the plan.
- Verified the mobile checkout example in an isolated Edge page at 390 px. The address input had zero associated labels and its placeholder disappeared after typing. A persistent label is the suggested fix. This test measured form behavior only.
- Created an in-memory approval diagram with inline SVG. Headless Edge found all four labels inside the rendered SVG at 390 and 1280 px, with three directed connectors for request, review and the two outcomes.

These are coordinator walkthroughs and fixture checks. Automatic discovery in a fresh Codex session, native upstream commands and complete third-party site builds remain untested.
