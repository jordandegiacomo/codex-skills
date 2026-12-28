# Codex Skill Library

Reusable skills for Codex, organized as independent, portable folders. This
repository includes UI/UX Pro Max with curated, source-linked additions and
validation, interactive coaching for understanding code changes, and narrated
whiteboard lessons for algorithms. It does not claim that all bundled
reference data or upstream implementation was authored here.

## Available skills

| Skill | Use it for | Runtime |
| --- | --- | --- |
| [UI/UX Pro Max](skills/ui-ux-pro-max/SKILL.md) | Layout, typography, accessibility, interaction patterns and stack-specific guidance | Python 3 for local search |
| [Explain My Changes](skills/explain-my-changes/SKILL.md) | Coaching and quizzes to understand uncommitted code changes before committing | Git and a local repository |
| [Code Explainer Video](skills/code-explainer-video/SKILL.md) | Narrated algorithm animations and code walkthroughs in any language | Animation renderer and narration source. Optional assembly with Python 3.9+, FFmpeg and ffprobe |

The machine-readable index is [catalog.json](catalog.json).

## Start here

- [Install or update a skill](docs/INSTALLATION.md)
- [Copyable macOS setup prompt](MAC_SETUP_PROMPT.md)
- [Add or improve a skill](CONTRIBUTING.md)
- [Research evidence and limitations](skills/ui-ux-pro-max/references/research-method.md)

## Repository layout

```text
skills/<skill-name>/
  SKILL.md                 Entry point and activation description
  references/              Detailed guidance and source references, as needed
  scripts/                 Runtime helpers and relevant tests, as needed
  data/                    Searchable reference data, when needed
docs/                      Installation and repository-level guidance
scripts/                   Repository validation and manifest maintenance
catalog.json               Skill index
skill-manifest.json        Reproducible skill-file checksums
```

Each skill stands alone. A new skill should not depend on unrelated skill folders
or turn every optional resource into required context. Supporting folders are
optional; add only what the workflow needs.

## Validate locally

```bash
python3 scripts/validate.py
python3 -m unittest discover -s skills/ui-ux-pro-max/scripts/tests
```

After intentional skill changes, regenerate the checksums and validate again:

```bash
python3 scripts/validate.py --write-manifest
python3 scripts/validate.py
```

GitHub Actions runs these checks on pushes and pull requests. The checks are
offline; they do not call paid APIs or fetch source media.

## Scope and provenance

Public source examples are selectively curated and retain evidence limitations.
They are not an exhaustive creator-profile review, usability study or target-
device benchmark. Existing resource attribution is preserved. Upstream materials
retain their own terms; no blanket license is asserted for all bundled content.

Stitch, shadcn and 21st.dev are separate tool integrations. Visualize and Imagegen
are separately managed capabilities. Cloning this library does not connect or
install those tools. Do not commit account data, credentials, raw media, complete
transcripts, personal project notes or machine-specific paths.
