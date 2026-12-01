# Adding and maintaining skills

1. Create `skills/<lowercase-hyphenated-name>/SKILL.md`. The YAML frontmatter
   must declare the same `name` as the folder and a clear `description` of when
   the skill applies. Avoid vague triggers that capture unrelated work.
2. Keep the entry point concise. Put substantial examples, source references or
   reusable scripts in supporting folders only when useful. Use relative links
   and resolve runtime helpers from the installed skill directory.
3. Add the skill to `catalog.json` and the README table. Declare actual runtime
   dependencies and distinguish bundled helpers from external tool integrations.
4. Include focused, offline checks where behavior warrants them. Keep tests
   self-contained; do not ship tests for upstream maintenance tools that are
   absent from this repository. Do not claim compatibility or successful tests
   that were not actually verified.
5. Run `python3 scripts/validate.py --write-manifest`, then
   `python3 scripts/validate.py`. Run the relevant skill's tests and inspect the
   diff. Checksums detect drift, not semantic correctness or secret safety.
6. Review the complete diff for secrets and personal information before publishing.
   Keep private notes, local machine paths, account identifiers, raw media and
   full transcripts out. Preserve public source attribution and applicable terms.

Prefer conditional patterns with a use case, accessible implementation and
verification steps. Consolidate repetition; separate observed demonstrations
from proposed adaptations and measured outcomes. Preserve existing skill names,
triggers and useful guidance when updating a skill.
