# Project Agent Instructions

Before working in this repository, check `.agents/skills`. Read only each immediate `*/SKILL.md` frontmatter first, then open and follow any matching project skill. Project-local skills override global/default guidance for this repository.

## Mandatory Reliability Rule

Default behavior must not use fallback logic, silent error paths, or degraded alternative flows. If a required dependency, configuration, account, folder, or runtime precondition is missing, fail fast with a clear actionable error instead of substituting defaults. Add fallback behavior only when it is functionally required and explicitly documented, or when the user explicitly requests it.

NEVER FUCKING HEDGE NEVER FUCKING HEDGE NEVER FUCKING HEDGE NEVER FUCKING HEDGE
