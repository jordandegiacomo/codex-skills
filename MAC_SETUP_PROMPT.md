# macOS Codex setup prompt

Install the UI/UX Pro Max skill from this public repository:
https://github.com/jordandegiacomo/codex-skills

1. Clone using the public HTTPS URL to ~/Projects/codex-skills if that directory
   does not exist. No repository authentication should be required for public
   read access. If a clone already exists, inspect its origin, history and local
   changes first. Preserve existing work. If histories differ, preserve the old
   clone outside skill-discovery directories and make a fresh clone; do not force
   reset user work or blindly merge unrelated histories.
2. Read README.md and AGENTS.md. Verify the complete skill folder against
   skill-manifest.json and read skills/ui-ux-pro-max/SKILL.md.
3. Inspect existing user skill installations, including ~/.agents/skills and
   the legacy ~/.codex/skills location. Avoid duplicate same-name skills. Back
   up an existing user-owned installation outside skill-discovery directories
   before replacing it. Preserve other skills and do not modify system or
   plugin-managed installations blindly; report conflicts.
4. Prefer a symlink from ~/.agents/skills/ui-ux-pro-max to the cloned
   skills/ui-ux-pro-max folder when safe. Verify the resolved entrypoint,
   frontmatter and relative references. Current official documentation:
   https://learn.chatgpt.com/docs/build-skills
5. Confirm how to invoke $ui-ux-pro-max in a new Codex conversation. Report the
   clone path, active installation, any backup and checks performed. If discovery
   does not refresh, explain whether restarting Codex is needed. Do not claim
   an application skill selector was checked unless it was actually observed.

This is an installation task, not permission to run source-ingestion batches,
paid APIs or production changes. Keep the guide's evidence limitations intact.
Stitch, shadcn, 21st.dev, Visualize and Imagegen are separate integrations or
managed capabilities; cloning this repository does not install them.
