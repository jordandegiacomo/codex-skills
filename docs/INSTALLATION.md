# Installation and updates

## Get the library

```bash
git clone https://github.com/jordandegiacomo/codex-skills.git
cd codex-skills
python3 scripts/validate.py
```

Public read access does not require GitHub authentication. Before reusing an
existing directory, inspect its remote and preserve local changes. If an older
clone has unrelated history, retain it as a backup and make a fresh clone rather
than forcing a reset or merging unrelated histories.

## Install one skill

Codex's documented user skill directory is `~/.agents/skills`. Inspect that
location and any legacy `~/.codex/skills` installation for a same-name skill.
Preserve a backup outside discovery directories before replacing user-owned
files; do not blindly modify plugin-managed or system installations.

If no same-name installation exists, run the following from the repository root:

```bash
mkdir -p "$HOME/.agents/skills"
# Run only when the destination does not already exist:
ln -s "$PWD/skills/ui-ux-pro-max" "$HOME/.agents/skills/ui-ux-pro-max"
```

Use the full folder, not just SKILL.md. Invoke `$ui-ux-pro-max` in a new Codex
conversation. Codex detects skill changes; if discovery has not refreshed,
restart the application. Verify the active source path rather than assuming a
second copy took precedence. See the
[official documentation](https://learn.chatgpt.com/docs/build-skills).

The [macOS setup prompt](../MAC_SETUP_PROMPT.md) guides an agent through these
checks. A symlink keeps the installation pointed at the local clone; it does
not synchronize that clone with GitHub automatically.

## Update deliberately

With a clean working tree, use `git pull --ff-only`, then run repository validation.
Preserve uncommitted work. Changes made on another computer need commit/push before
they can be pulled. No background synchronization is configured.

## Runtime requirements

UI/UX Pro Max's search is Python 3 and standard-library only. Its optional
searchable data and source references are bundled. Connected design tools remain
separate and must be available in the host environment.
