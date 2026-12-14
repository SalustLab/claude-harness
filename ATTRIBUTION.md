# Sources and redistribution notices

This is an independently adapted harness. It is not an official distribution of
the upstream projects, and their authors do not endorse it. Source links are
attribution, not runtime dependencies. Upstream sources/licenses were reviewed
on 2026-11-11.

| Content | Source | License |
|---|---|---|
| `diagnose` | [Matt Pocock: diagnosing-bugs](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | MIT |
| `grill-with-docs` | [grill-with-docs](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs), [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling), [domain-modeling](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) | MIT |
| `improve-codebase-architecture` | [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) | MIT |
| `brainstorming` | [Jesse Vincent / obra: Superpowers](https://github.com/obra/superpowers/tree/main/skills/brainstorming) | MIT |
| `diff-review` | [Matt Pocock: code-review @ 4ae2317](https://github.com/mattpocock/skills/tree/4ae2317ddb22/skills/engineering/code-review) | MIT |
| `security-audit` | [Sentry: security-review @ e94f222](https://github.com/getsentry/skills/tree/e94f22214528/skills/security-review); references derived from the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Apache-2.0; OWASP-derived references CC BY-SA 4.0 |
| `skill-scanner` | [Sentry: skill-scanner @ e94f222](https://github.com/getsentry/skills/tree/e94f22214528/skills/skill-scanner) | Apache-2.0 |
| `web-design-guidelines` | [Vercel Labs: agent-skills @ 1a2c79d](https://github.com/vercel-labs/agent-skills/tree/1a2c79d4e6c4/skills/web-design-guidelines); rules snapshot from [web-interface-guidelines @ 434b7f9](https://github.com/vercel-labs/web-interface-guidelines/tree/434b7f913646) | MIT |
| `skill-creator`, including grader and comparator agents | [Anthropic: skill-creator @ 2c5958e](https://github.com/anthropics/skills/tree/2c5958ecac7c/skills/skill-creator) | Apache-2.0 |
| `handoff` | [Matt Pocock: handoff @ adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd/skills/productivity/handoff) | MIT |
| `text-humanizer` | [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), [Wikipedia:Signs of AI writing/Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) (retrieved 2026-12-11) | CC BY-SA 4.0 |

`prompt-engineer` is original MIT-licensed harness work. Its design draws
on the distinction between prompt creation, repair and adaptation in
[Prompt Master](https://github.com/nidhinjs/prompt-master), the modular
guides in [albert-mr/promptify](https://github.com/albert-mr/promptify)
and the use of local context in
[tolimarchuk/promptify-skill](https://github.com/tolimarchuk/promptify-skill).
It bundles no files from those projects.

Optional, not vendored: the harness recommends the
[`ponytail`](https://github.com/DietrichGebert/ponytail) plugin (MIT, Dietrich
Gebert); it is installed separately by the user's choice.

Adaptations include local names that keep built-in commands available
(`diff-review`, `security-audit`), Git and SVN support, removal of pre-approved
tool grants and automatic installs, pinned offline fallbacks, local workflow
handoffs, generic environment/tool fallbacks,
scoped authorization, evidence guidance, glossary compatibility and opt-in style.
The Stop hook, `release-readiness`, agent-readiness checklist, installer, eval and
validation scripts in `skill-creator`, tests and bootstrap documents
include original harness contributions under the root MIT license.

Upstream notices are retained in each derived skill's `LICENSE`, so installation
carries the corresponding terms. Full copies also live in `LICENSES/`.
Apache-licensed skills carry modification notices in their `SKILL.md` metadata or the modified
reference files. The `security-audit` `LICENSE` holds both the Apache-2.0 text
and the OWASP CC BY-SA 4.0 notice; adaptations of those references stay under
CC BY-SA 4.0.
Do not replace these notices with the root license when redistributing.
