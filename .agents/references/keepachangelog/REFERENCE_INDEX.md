# Keep a Changelog Reference Index

Use this file before editing the project `CHANGELOG.md`.

## Local Rules

- Keep `## [Unreleased]` as the first changelog section.
- Add unreleased entries under standard Keep a Changelog categories only: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`.
- Use short, concrete, past-tense bullet points.
- Include a scope in parentheses when it improves clarity, such as `(email server)` or `(MCPM)`.
- Do not add empty category headings unless the file already uses that style.
- Do not create a version section until the user asks to release or tag the project.

## Release Rules

When preparing a release:

- Move relevant `Unreleased` bullets into `## [X.Y.Z] - YYYY-MM-DD`.
- Insert the new version section directly below `## [Unreleased]`.
- Keep version sections in descending order, latest first.
- Keep dates in `YYYY-MM-DD` format.
- Leave `## [Unreleased]` present after release preparation.

## Source References

- Keep a Changelog: https://keepachangelog.com/en/1.1.0/
- Semantic Versioning: https://semver.org/spec/v2.0.0.html
- Dated local mirror: `.agents/references/keep-a-changelog/2026-04-27/`

## Project Notes

This project had no releases when the changelog was initialized. Treat the initial project setup and agent-reference work as unreleased until a first version is explicitly prepared.

After the project revert, old app-scaffold changelog entries are no longer authoritative. Use `git status`, `git diff --stat`, and the current file tree to describe only changes that still exist in the post-revert workspace.
