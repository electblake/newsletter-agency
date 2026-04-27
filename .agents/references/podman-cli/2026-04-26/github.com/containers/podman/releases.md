<!--
source: https://github.com/containers/podman/releases
retrieved: 2026-04-26T20:17:03.972478+00:00
final_url: https://github.com/containers/podman/releases
content_type: text/html
-->

# Releases · containers/podman · GitHub

[Skip to content](https://github.com/containers/podman/releases#start-of-content)

## Navigation Menu

Toggle navigation

[https://github.com/](https://github.com/)

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fcontainers%2Fpodman%2Freleases)

Appearance settings

Search or jump to...

# Search code, repositories, users, issues, pull requests...

 Search 

Clear

[Search syntax tips](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax)

#  Provide feedback 

We read every piece of feedback, and take your input very seriously.

Include my email address so I can be contacted

 Cancel  Submit feedback 

#  Saved searches 

## Use saved searches to filter your results more quickly

Name

Query

 To see all available qualifiers, see our [documentation](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax) . 

 Cancel  Create saved search 

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fcontainers%2Fpodman%2Freleases)

[Sign up](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E%2Freleases%2Findex&source=header-repo&source_repo=containers%2Fpodman)

Appearance settings

Resetting focus

You signed in with another tab or window. Reload  to refresh your session. You signed out in another tab or window. Reload  to refresh your session. You switched accounts on another tab or window. Reload  to refresh your session. Dismiss alert

{{ message }}

[containers](https://github.com/containers) /[podman](https://github.com/containers/podman) Public

- [Notifications](https://github.com/login?return_to=%2Fcontainers%2Fpodman) You must be signed in to change notification settings

- [Fork 3.1k](https://github.com/login?return_to=%2Fcontainers%2Fpodman)

- 

[Star 31.5k](https://github.com/login?return_to=%2Fcontainers%2Fpodman)

# Releases: containers/podman

Releases · containers/podman

## v5.8.2

 14 Apr 17:56 

[github-actions](https://github.com/apps/github-actions)

[v5.8.2](https://github.com/containers/podman/tree/v5.8.2)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[5b263b5](https://github.com/containers/podman/commit/5b263b5f5b48004a87caac44e67349a8266d9ef4)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.8.2](https://github.com/containers/podman/releases/tag/v5.8.2)[Latest](https://github.com/containers/podman/releases/latest)

[Latest](https://github.com/containers/podman/releases/latest)

### Security

- This release addresses [CVE-2026-33414](https://github.com/advisories/GHSA-hc8w-h2mf-hp59) , where the `podman machine init --image` command when run on Windows using the Hyper-V backend can run Powershell-escaped commands from the user-specified image path on in a Powershell session on the host ([GHSA-hc8w-h2mf-hp59](https://github.com/containers/podman/security/advisories/GHSA-hc8w-h2mf-hp59) ).

### Bugfixes

- Fixed a bug where containers with the `unless-stopped` restart policy would not restart after a reboot when `podman-restart.service` was enabled ([#28152](https://github.com/containers/podman/issues/28152) ).

- Fixed a bug where setting `Entrypoint=""` in a Quadlet `.container` file did not clear the container's entrypoint ([#28213](https://github.com/containers/podman/issues/28213) ).

- Fixed a bug where setting a `HealthCmd` in a Quadlet `.container` file to a command that included double-quotes (`"`) would result in a nonfunctional healthcheck due to a parsing issue ([#28409](https://github.com/containers/podman/issues/28409) ).

- Fixed a bug where FreeBSD systems could panic when inspecting containers created with the `host` network mode ([#28289](https://github.com/containers/podman/issues/28289) ).

### API

- Fixed a bug where the Libpod System Check endpoint could perform operations with bad data after returning a 400 error ([#28350](https://github.com/containers/podman/issues/28350) ).

- Fixed a bug where the remote attach API for containers (Libpod & Compat) could panic due to a rare race condition ([#28277](https://github.com/containers/podman/issues/28277) ).

- Fixed a bug where the Secret Create API could not create functional secrets using the `shell` driver due to options from the default driver being improperly added.

### Misc

- Updated Buildah to v1.43.1

- Updated the containers/common library to v0.67.1

- Updated the containers/image library to v5.39.2

Assets 17

- 

[podman-5.8.2-setup.exe](https://github.com/containers/podman/releases/download/v5.8.2/podman-5.8.2-setup.exe)

sha256:a836d0ee038db37fe6686a1d8b894bffb3b8288b857d3248b2f91597567611ad

26.8 MB 2026-04-14T17:56:34Z

- 

[podman-installer-macos-amd64.pkg](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-macos-amd64.pkg)

sha256:2312f91523aeb168709f35d41576ade763c891c3991befe7173aac0edf133af9

58.7 MB 2026-04-14T17:56:34Z

- 

[podman-installer-macos-arm64.pkg](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-macos-arm64.pkg)

sha256:8aeaa329cd86c502156d9ca6608776e9b72d0f6cc082255c31c8a936f64bbc8c

56.9 MB 2026-04-14T17:56:34Z

- 

[podman-installer-macos-universal.pkg](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-macos-universal.pkg)

sha256:17992d3fc5a9dc7bd6f591d1c5f5dcf13e064cc2e672e9cd456d4a5707ff97e1

81.9 MB 2026-04-14T17:56:34Z

- 

[podman-installer-windows-amd64.exe](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-windows-amd64.exe)

sha256:a836d0ee038db37fe6686a1d8b894bffb3b8288b857d3248b2f91597567611ad

26.8 MB 2026-04-14T17:56:34Z

- 

[podman-installer-windows-amd64.msi](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-windows-amd64.msi)

sha256:eda54f26f9695d198d9a679fa45ae24ba35b78444f432b5fe0c122c5a3624c57

26.1 MB 2026-04-14T17:56:36Z

- 

[podman-installer-windows-arm64.exe](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-windows-arm64.exe)

sha256:f04a2c6c57d8d138ad5ffdc321df3caa48497d62c155bdfcb535c42a39ba8298

24.8 MB 2026-04-14T17:56:36Z

- 

[podman-installer-windows-arm64.msi](https://github.com/containers/podman/releases/download/v5.8.2/podman-installer-windows-arm64.msi)

sha256:77e9810e7598ef588b1fe7a850bf6baf572b30545dde82879a31638708c97bcd

24.1 MB 2026-04-14T17:56:37Z

- 

[podman-remote-release-darwin_amd64.zip](https://github.com/containers/podman/releases/download/v5.8.2/podman-remote-release-darwin_amd64.zip)

sha256:8c54f845651fd606512debd509a273f7a8d20e6ab0adb372a46863608275aa78

25 MB 2026-04-14T17:56:38Z

- 

[podman-remote-release-darwin_arm64.zip](https://github.com/containers/podman/releases/download/v5.8.2/podman-remote-release-darwin_arm64.zip)

sha256:2379bcb0bf320df5deccf84115337109d3f9051f7d017948ee68a92ce932e798

23.5 MB 2026-04-14T17:56:38Z

- 

[Source code (zip)](https://github.com/containers/podman/archive/refs/tags/v5.8.2.zip)

2026-04-14T13:26:05Z

- 

[Source code (tar.gz)](https://github.com/containers/podman/archive/refs/tags/v5.8.2.tar.gz)

2026-04-14T13:26:05Z

- 

 Show all 17 assets Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 7 m-ueberall, tiawl, lslonina, maciejcieslar, kavishgr, miah0x41, and i0tool5 reacted with thumbs up emoji 🎉 2 i0tool5 and igor-shtein reacted with hooray emoji 🚀 6 finn-braun, larouxn, kavishgr, oliversalzburg, blegat, and i0tool5 reacted with rocket emoji

All reactions

- 👍 7 reactions

- 🎉 2 reactions

- 🚀 6 reactions

12 people reacted

## v5.8.1

 11 Mar 20:03 

[github-actions](https://github.com/apps/github-actions)

[v5.8.1](https://github.com/containers/podman/tree/v5.8.1)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[c6077f6](https://github.com/containers/podman/commit/c6077f645788743258a1a749f8005b4fb3cbe533)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.8.1](https://github.com/containers/podman/releases/tag/v5.8.1)

### Bugfixes

- Fixed a critical bug where automatic migration from BoltDB to SQLite after a reboot could perform a partial migration, with some containers in SQLite and some remaining in BoltDB, when Quadlets were in use ([#28215](https://github.com/containers/podman/issues/28216) ). For those who encountered this bug with 5.8.0 there is no way to automatically recover. If you do not have persistent containers/pods/volumes (i.e. all containers are run using Quadlets) then the easiest option is to move the `db.sql` file in Podman's storage directory to `db.sql.bak` (or similar) and reboot again with v5.8.1 to attempt another migration. Please contact the maintainers with any issues during migration and we will assist as able.

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 13 egoan82, ddubnyk, StudentWeis, nokklair, tiawl, m-ueberall, chfly2000, tnk4on, maciejcieslar, xseman, and 3 more reacted with thumbs up emoji 🎉 2 methbkts and SE962582C reacted with hooray emoji ❤️ 2 nokklair and DriedMachine reacted with heart emoji 🚀 3 egoan82, StudentWeis, and SE962582C reacted with rocket emoji 👀 3 finn-braun, runiq, and SE962582C reacted with eyes emoji

All reactions

- 👍 13 reactions

- 🎉 2 reactions

- ❤️ 2 reactions

- 🚀 3 reactions

- 👀 3 reactions

17 people reacted

## v5.8.0

 12 Feb 18:58 

[github-actions](https://github.com/apps/github-actions)

[v5.8.0](https://github.com/containers/podman/tree/v5.8.0)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[07efc23](https://github.com/containers/podman/commit/07efc23e05c3d9aa15a0f30d57194737bfc4b6b1)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.8.0](https://github.com/containers/podman/releases/tag/v5.8.0)

### Features

- The `podman quadlet install` command can now install files which contain multiple separate Quadlet files. The files must be separated with a `---` delimeter on a new line, and each section must begin with a `# FileName=<name>` line to name the new Quadlet ([#27384](https://github.com/containers/podman/pull/27384) ).

- Quadlet `.container` files now support a new key, `AppArmor`, for configuring the container's AppArmor profile ([#27095](https://github.com/containers/podman/issues/27095) ).

- When running the `podman artifact add` command against a `podman machine` VM, if the path being loaded or built is shared into the VM, Podman will load it from the VM's filesystem instead of streaming the data through the REST API, improving performance ([#26321](https://github.com/containers/podman/issues/26321) ).

- The `podman update` command now features a new option, `--ulimit`, to update container ulimits ([#26381](https://github.com/containers/podman/issues/26381) ).

- The `podman exec` command now features a new option, `--no-session`, which disables tracking of the exec session to improve performance and startup time ([#26588](https://github.com/containers/podman/issues/26588) ).

### Changes

- Podman will now automatically attempt to migrate legacy BoltDB databases to SQLite when the system reboots. This is necessary as support for BoltDB will be removed in Podman 6.0 in May. If automatic migration is not possible, a new option, `podman system migrate --migrate-db`, will manually force a migration.

- The `podman secret create -` command no longer requires that the secret be provided through a pipe, and instead allows typing the secret through the terminal ([#27879](https://github.com/containers/podman/issues/27879) ).

### Bugfixes

- Fixed a bug where containers created by `podman play kube` with a healthcheck using the `initialDelaySeconds` option would run healthchecks before the initial delay had expired ([#27678](https://github.com/containers/podman/issues/27678) ).

- Fixed a bug where healthchecks would sometimes fail to execute due to systemd rate limits.

- Fixed a bug where the `podman export` command would emit a `Mount` event instead of an `Export` event.

- Fixed a bug where the `podman kube play` command incorrectly handled precedence between environment variables set by both the `envFrom` and `env` fields ([#27287](https://github.com/containers/podman/issues/27287) ).

- Fixed a bug where the `podman kube play` command would panic when parsing Pod YAML missing the `image` field ([#27784](https://github.com/containers/podman/issues/27784) ).

- Fixed a bug where the `podman volume mount` command returned empty paths when volumes were handled by a plugin driver ([#27858](https://github.com/containers/podman/issues/27858) ).

- Fixed a bug where containers created with `--rootfs` instead of from an image would show that they had a healthcheck in the `starting` state even if no healthcheck was defined ([#27651](https://github.com/containers/podman/issues/27651) ).

- Fixed a bug where the `podman build` command's `--pull=newer` option did not function correctly ([#22845](https://github.com/containers/podman/issues/22845) ).

- Fixed a bug where the `RequiresMountsFor` field in Quadlet `.container` files incorrectly handled bind-mount paths which contained spaces.

- Fixed a bug where the remote Podman client's `podman run --detach-keys` option did not accept an empty string (IE, no detach keys) ([#27414](https://github.com/containers/podman/issues/27414) ).

- Fixed a bug where the remove Podman client's `podman build --secret ... env=VAR` option would incorrectly try to read the environment variable on the server side, instead of from the client ([#27494](https://github.com/containers/podman/issues/27494) ).

- Fixed a bug where the `podman artifact push` and `podman artifact pull` commands ignored authentication credentials given by the `--authfile` option ([#27421](https://github.com/containers/podman/issues/27421) ).

- Fixed a bug where Windows paths were incorrectly handled under some circumstances when using the HyperV machine provider ([#27571](https://github.com/containers/podman/issues/27571) ).

- Fixed a bug where the `podman run --pod-id-file` option was not properly validated, allowing the creation of containers in pods with improper user namespace configuration ([#26848](https://github.com/containers/podman/issues/26848) ).

### API

- Added new APIs for interacting with Quadlets, including `GET /libpod/quadlets/{name}/file` (print contents of a Quadlet file), `GET /libpod/quadlets/{name}/exists` (check if the given Quadlet exists), `POST /libpod/quadlets` (install one or more Quadlets), `DELETE /libpod/quadlets` (remove one or more Quadlets), and `DELETE /libpod/quadlets/{name}` (remove a single Quadlet).

- Fixed a bug where the Compat and Libpod Logs endpoints for Containers did not use nanosecond-level precision for reported timestamps ([#27961](https://github.com/containers/podman/issues/27691) ).

- Fixed a bug where the Compat Create endpoint for Containers incorrectly handled healthcheck commands with arguments containing spaces ([#26519](https://github.com/containers/podman/issues/26519) ).

- Fixed a bug where the Compat Remove endpoint for Secrets was misnamed as `DELETE /secret/{name}` instead of `DELETE /secrets/{name}` ([#27548](https://github.com/containers/podman/issues/27548) ).

### Misc

- Updated Buildah to v1.43.0

- Updated the containers/storage library v1.62.0

- Updated the containers/image library to v5.39.1

- Updated the containers/common library to v0.67.0

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 17 m-ueberall, bricss, timcoding1988, ldalves, tnk4on, i0tool5, egoan82, tiawl, NiklasBr, pardnchiu, and 7 more reacted with thumbs up emoji 🎉 16 larouxn, timcoding1988, adriens, henriqueffc, Pyrobrick, bricss, ldalves, tnk4on, runiq, i0tool5, and 6 more reacted with hooray emoji ❤️ 8 larouxn, timcoding1988, adriens, bricss, ldalves, tnk4on, SE962582C, and kavishgr reacted with heart emoji 🚀 14 larouxn, timcoding1988, adriens, bricss, ldalves, tnk4on, johbar, i0tool5, egoan82, lin72h, and 4 more reacted with rocket emoji

All reactions

- 👍 17 reactions

- 🎉 16 reactions

- ❤️ 8 reactions

- 🚀 14 reactions

28 people reacted

## v5.8.0-RC1

 10 Feb 20:34 

[github-actions](https://github.com/apps/github-actions)

[v5.8.0-rc1](https://github.com/containers/podman/tree/v5.8.0-rc1)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[cf25144](https://github.com/containers/podman/commit/cf2514451d4d51d1f44a663292019e3651c7ecbe)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.8.0-RC1](https://github.com/containers/podman/releases/tag/v5.8.0-rc1) Pre-release

Pre-release

### Features

- The `podman quadlet install` command can now install files which contain multiple separate Quadlet files. The files must be separated with a `---` delimeter on a new line, and each section must begin with a `# FileName=<name>` line to name the new Quadlet ([#27384](https://github.com/containers/podman/pull/27384) ).

- Quadlet `.container` files now support a new key, `AppArmor`, for configuring the container's AppArmor profile ([#27095](https://github.com/containers/podman/issues/27095) ).

- When running the `podman artifact add` command against a `podman machine` VM, if the path being loaded or built is shared into the VM, Podman will load it from the VM's filesystem instead of streaming the data through the REST API, improving performance ([#26321](https://github.com/containers/podman/issues/26321) ).

- The `podman update` command now features a new option, `--ulimit`, to update container ulimits ([#26381](https://github.com/containers/podman/issues/26381) ).

- The `podman exec` command now features a new option, `--no-session`, which disables tracking of the exec session to improve performance and startup time ([#26588](https://github.com/containers/podman/issues/26588) ).

### Changes

- The `podman secret create -` command no longer requires that the secret be provided through a pipe, and instead allows typing the secret through the terminal ([#27879](https://github.com/containers/podman/issues/27879) ).

### Bugfixes

- Fixed a bug where containers created by `podman play kube` with a healthcheck using the `initialDelaySeconds` option would run healthchecks before the initial delay had expired ([#27678](https://github.com/containers/podman/issues/27678) ).

- Fixed a bug where healthchecks would sometimes fail to execute due to systemd rate limits.

- Fixed a bug where the `podman export` command would emit a `Mount` event instead of an `Export` event.

- Fixed a bug where the `podman kube play` command incorrectly handled precedence between environment variables set by both the `envFrom` and `env` fields ([#27287](https://github.com/containers/podman/issues/27287) ).

- Fixed a bug where the `podman kube play` command would panic when parsing Pod YAML missing the `image` field ([#27784](https://github.com/containers/podman/issues/27784) ).

- Fixed a bug where the `podman volume mount` command returned empty paths when volumes were handled by a plugin driver ([#27858](https://github.com/containers/podman/issues/27858) ).

- Fixed a bug where containers created with `--rootfs` instead of from an image would show that they had a healthcheck in the `starting` state even if no healthcheck was defined ([#27651](https://github.com/containers/podman/issues/27651) ).

- Fixed a bug where the `podman build` command's `--pull=newer` option did not function correctly ([#22845](https://github.com/containers/podman/issues/22845) ).

- Fixed a bug where the `RequiresMountsFor` field in Quadlet `.container` files incorrectly handled bind-mount paths which contained spaces.

- Fixed a bug where the remote Podman client's `podman run --detach-keys` option did not accept an empty string (IE, no detach keys) ([#27414](https://github.com/containers/podman/issues/27414) ).

- Fixed a bug where the remove Podman client's `podman build --secret ... env=VAR` option would incorrectly try to read the environment variable on the server side, instead of from the client ([#27494](https://github.com/containers/podman/issues/27494) ).

- Fixed a bug where the `podman artifact push` and `podman artifact pull` commands ignored authentication credentials given by the `--authfile` option ([#27421](https://github.com/containers/podman/issues/27421) ).

- Fixed a bug where Windows paths were incorrectly handled under some circumstances when using the HyperV machine provider ([#27571](https://github.com/containers/podman/issues/27571) ).

- Fixed a bug where the `podman run --pod-id-file` option was not properly validated, allowing the creation of containers in pods with improper user namespace configuration ([#26848](https://github.com/containers/podman/issues/26848) ).

### API

- Added new APIs for interacting with Quadlets, including `GET /libpod/quadlets/{name}/file` (print contents of a Quadlet file), `GET /libpod/quadlets/{name}/exists` (check if the given Quadlet exists), `POST /libpod/quadlets` (install one or more Quadlets), `DELETE /libpod/quadlets` (remove one or more Quadlets), and `DELETE /libpod/quadlets/{name}` (remove a single Quadlet).

- Fixed a bug where the Compat and Libpod Logs endpoints for Containers did not use nanosecond-level precision for reported timestamps ([#27961](https://github.com/containers/podman/issues/27691) ).

- Fixed a bug where the Compat Create endpoint for Containers incorrectly handled healthcheck commands with arguments containing spaces ([#26519](https://github.com/containers/podman/issues/26519) ).

- Fixed a bug where the Compat Remove endpoint for Secrets was misnamed as `DELETE /secret/{name}` instead of `DELETE /secrets/{name}` ([#27548](https://github.com/containers/podman/issues/27548) ).

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 5 tiawl, kavishgr, egoan82, YardRat0117, and chfly2000 reacted with thumbs up emoji 🎉 5 danie-dejager, i0tool5, kavishgr, maciejcieslar, and xgimp reacted with hooray emoji 🚀 5 larouxn, egoan82, i0tool5, kavishgr, and xgimp reacted with rocket emoji

All reactions

- 👍 5 reactions

- 🎉 5 reactions

- 🚀 5 reactions

10 people reacted

## v5.7.1

 10 Dec 16:38 

[github-actions](https://github.com/apps/github-actions)

[v5.7.1](https://github.com/containers/podman/tree/v5.7.1)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[f845d14](https://github.com/containers/podman/commit/f845d14e941889ba4c071f35233d09b29d363c75)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.7.1](https://github.com/containers/podman/releases/tag/v5.7.1)

### Bugfixes

- Fixed a bug where adding devices to emulated Linux containers on FreeBSD did not work.

- Fixed a bug where the `podman system migrate` command could panic under certain circumstances when run rootless.

- Fixed a bug where Podman would sometimes not correctly recreate the rootless user namespace when Conmon and the rootless pause process were unexpectedly killed.

- Fixed a bug where the `podman kube play` command could leak file descriptors.

### Misc

- Updated Buildah to v1.42.2

- Updated containers/common to v0.66.1

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 18 eddyizm, tiawl, ethancane, chfly2000, kavishgr, showmidelo, egoan82, nokklair, Corruptru, m-ueberall, and 8 more reacted with thumbs up emoji 🎉 5 methbkts, Corruptru, i0tool5, SE962582C, and ryannix123 reacted with hooray emoji ❤️ 8 francoism90, henriqueffc, ethancane, larouxn, fxamacker, kavishgr, Corruptru, and SE962582C reacted with heart emoji

All reactions

- 👍 18 reactions

- 🎉 5 reactions

- ❤️ 8 reactions

24 people reacted

## v5.7.0

 11 Nov 19:04 

[github-actions](https://github.com/apps/github-actions)

[v5.7.0](https://github.com/containers/podman/tree/v5.7.0)

 This tag was signed with the committer’s verified signature . 

[https://github.com/lsm5](https://github.com/lsm5)[lsm5](https://github.com/lsm5)  Lokesh Mandvekar 

GPG key ID: 1C1EDD7CC7C3A0DD

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[0370128](https://github.com/containers/podman/commit/0370128fc8dcae93533334324ef838db8f8da8cb)

 This commit was signed with the committer’s verified signature . 

[https://github.com/lsm5](https://github.com/lsm5)[lsm5](https://github.com/lsm5)  Lokesh Mandvekar 

GPG key ID: 1C1EDD7CC7C3A0DD

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.7.0](https://github.com/containers/podman/releases/tag/v5.7.0)

### Security

- This release addresses [CVE-2025-52881](https://github.com/advisories/GHSA-cgrx-mc8f-2prm) , where arbitrary write gadgets and procfs write redirects allowed runc container escape and denial of service.

### Features

- The remote Podman client and `podman system service` API server now support encrypting connections with TLS and mTLS, including client authentication by certificate ([#24583](https://github.com/containers/podman/issues/24583) ).

- The `podman system connection add` command can now create connections to TCP sockets with TLS and mTLS encryption.

- The `podman run` and `podman create` commands now support two new options, `--creds` and `--cert-dir`, to manage logging into registries to pull images.

- The `podman kube play` and `podman kube down` commands can now accept multiple files as input, creating or removing more than one pod or deployment with the same command ([#26274](https://github.com/containers/podman/blob/v5.7.0/github.com/containers/podman/issues/26274) ).

- The `podman kube play` command now supports a new option, `--no-pod-prefix`, to disable prefixing container names with pod names. Please note that this can cause pods to fail to create if the pod shares a name with a container ([#26396](https://github.com/containers/podman/issues/26396) ).

- The `podman machine init` command now supports a new option, `--tls-verify`, to control whether the machine image can be pulled from registries without a trusted TLS certificate, with the default being `true` (TLS verification on) ([#26517](https://github.com/containers/podman/issues/26517) ).

- When running the `podman image load` and `podman build` commands against a `podman machine` VM, if the path being loaded or built is shared into the VM, Podman will load it from the VM's filesystem instead of streaming the data through the REST API, improving performance ([#26321](https://github.com/containers/podman/issues/26321) ).

- A default location for container log files when using the `k8s-file` log driver can now be specified with the `log_path` option in `containers.conf`.

- Default flags for the OCI runtime can now be set with the `runtimes_flags` option in `containers.conf`.

- The `podman artifact remove` command can now accept multiple arguments, for example, `podman artifact rm artifact1 artifact2`.

- The `podman wait` command now supports a new option, `--return-on-first`, which causes `podman wait` to return after any  container matches the condition, as opposed to waiting for all  containers to match ([#26691](https://github.com/containers/podman/issues/26691) ).

- The `podman container restore` command now supports a new option, `--tcp-close`, allowing containers with active TCP connections to be restored multiple times.

- Quadlet now features support for a new file type, `.artifact`, allowing OCI artifacts to be managed with Quadlet ([#25778](https://github.com/containers/podman/issues/25778) ).

- Quadlet `.container` files now support a new key, `HttpProxy`, to disable the automatic forwarding of HTTP proxy options from the host into the container ([#26925](https://github.com/containers/podman/issues/26925) ).

- Quadlet `.pod` files now support a new key, `StopTimeout`, to configure the stop timeout for the pod ([#27120](https://github.com/containers/podman/issues/27120) ).

- Quadlet `.build` files now support two new keys, `BuildArg` and `IgnoreFile`, to specify build arguments and an ignore file ([#27065](https://github.com/containers/podman/issues/27065)  and [#27268](https://github.com/containers/podman/issues/27268) ).

- Quadlet `.kube` files now support multiple YAML files in a single `.kube` file.

- Quadlet now supports templated dependencies for volumes and networks ([#25136](https://github.com/containers/podman/issues/25136) ).

- The `podman quadlet install` command now supports a new option, `--replace`, which will replace any existing Quadlet with a conflicting name ([#26930](https://github.com/containers/podman/issues/26930) ).

- The `podman quadlet print` command now has a new alias, `podman quadlet cat` ([#27296](https://github.com/containers/podman/issues/27296) ).

- The remote Podman client's `podman artifact remove` command now supports the `--all` option.

- The `podman artifact add` command now supports a new option, `--replace`, which will replace any existing artifact with the given name ([#27082](https://github.com/containers/podman/issues/27082) ).

- The `podman artifact rm` command now supports a new option, `--ignore`, which will suppress errors when attempting to remove an artifact that does not exist ([#27084](https://github.com/containers/podman/issues/27084) ).

- The `podman artifact list` command now includes artifact creation time in its output ([#27314](https://github.com/containers/podman/issues/27314) ).

- The `podman artifact list --format` option now supports two new format keys, `VirtualSize`, returning the size of the artifact in integer bytes, and `CreatedAt`, returning the time the artifact was created as an RFC3339 timestamp (the existing `Size` and `Created` fields returned human-readable information) ([#27085](https://github.com/containers/podman/issues/27085) ).

- The `podman artifact inspect` command now supports a new option, `--format`, to return specific information about an artifact with user-specified formatting ([#27112](https://github.com/containers/podman/issues/27112) ).

### Changes

- In preparation for a planned removal of the BoltDB database in Podman 6.0, a warning has been added for installations still using BoltDB. These warnings were added in Podman 5.6, but were not visible by default; they now are. They can be suppressed with the `SUPPRESS_BOLTDB_WARNING=true` environment variable.

- A new Windows installer has been introduced with a simpler single MSI architecture that supports both user-scope (no admin required) and machine-scope installations. Note: To use the new installer, users must uninstall existing Podman installations before using the new installer, but all containers, images, machines, and other data will be preserved. The old installer is still provided to ensure backwards compatibility, though it will be removed in a future release ([#22994](https://github.com/containers/podman/issues/22994)  and [#25968](https://github.com/containers/podman/issues/25968) ).

- Podman now requires Go 1.24.

- When the `-p`/`--publish` and `--network=ns:/path` options are used together when creating a container, Podman will not warn that the `-p` option will be ignored as an existing namespace is in use (this has always been the case, but Podman now prints a warning about it) ([#26663](https://github.com/containers/podman/issues/26663) ).

- The `podman stats` command now provides additional information about container resource utilization when run on FreeBSD.

- Shell autocompletion has been enabled for the `--sysctl` option to `podman create` and `podman run`, and the `--interface-name` option to `podman network create`.

- Artifacts created by Podman now include a creation timestamp by default, stored in the `org.opencontainers.image.created` annotation ([#27081](https://github.com/containers/podman/issues/27081) ).

- The `podman inspect` command can now inspect artifacts.

- The `podman artifact add` command can now override the `org.opencontainers.image.title` annotation in created artifacts.

- Podman can now optionally be built with Sequoia-PGP support. When so built, the `--sign-by-sq-fingerprint` option allows signing images using Seqoia-PGP keys.

### Bugfixes

- Fixed a bug where the `--filter ancestor=` option to `podman ps` required complete matches, unlike Docker (which matched substrings) ([#26623](https://github.com/containers/podman/issues/26623) ).

- Fixed a bug where the `--filter label=` option to `podman events` did not support key-only matches (as `podman os --filter label=` does) ([#26702](https://github.com/containers/podman/issues/26702) ).

- Fixed a bug where Quadlet could panic when a `Mount` was given without a `source` being specified.

- Fixed a bug where Quadlet would fail to generate for a `.build` file when a systemd specifier was used in the `[Build]` section ([#26746](https://github.com/containers/podman/issues/26746) ).

- Fixed a bug where the `podman info` command could panic when `/proc/sys/fs/binfmt_misc` was not mounted.

- Fixed a bug where the remote Podman client could lose some initial bytes of output from attach sessions (`podman run`, `podman exec`, `podman attach`) due to a race condition ([#26951](https://github.com/containers/podman/issues/26951) ).

- Fixed a bug where the `podman build` command was ignoring SBOM related options ([#23915](https://github.com/containers/podman/issues/23915) ).

- Fixed a bug where the `--userns=ns:/path` option to `podman create` and `podman run` was broken with runc 1.1.11 and higher ([#27148](https://github.com/containers/podman/issues/27148) ).

- Fixed a bug where `podman machine` on Windows would always re-pull machine images when using the WSL provider, even if an the image had already been pulled and was present on disk.

### API

- Added a new API endpoint to list quadlets (`GET /libpod/quadlets/json`).

- The Compat Inspect endpoint for Images no longer includes the `ContainerConfig` field. To access image configuration, use the `Config` field instead. This matches changes made by Docker in the v1.45 API.

- Fixed a bug where the Stats and Commit endpoints for Containers (compat & libpod), the Push, Commit, Push, and Pull endpoints for Images (compat & libpod), and the Push endpoint for Manifests (libpod) were not returning a `Content-Type` header.

### Misc

- Error messages returned when an incomplete `--device` option (for example `--device /dev/fuse::`) is passed to `podman create` or `podman run` have been improved.

- Updated Buildah to v1.42.0

- Updated the containers/image library to v5.38.0

- Updated the containers/storage library to v1.61.0

- Updated the containers/common library to v0.66.0

- The containers/image, containers/storage, and containers/common libraries are now sourced from the [containers/co...

[Read more](https://github.com/containers/podman/releases/tag/v5.7.0)

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 22 henriqueffc, yairfalse, nimdrak, egoan82, kavishgr, methbkts, akira6592, NiklasBr, chfly2000, showmidelo, and 12 more reacted with thumbs up emoji 😄 1 MartinX3 reacted with laugh emoji 🎉 12 larouxn, adriens, jawnsy, nimdrak, kavishgr, reneleonhardt, SE962582C, xgimp, tyler92, nokklair, and 2 more reacted with hooray emoji ❤️ 8 larouxn, adriens, jawnsy, nimdrak, kavishgr, SE962582C, xgimp, and MartinX3 reacted with heart emoji 🚀 11 larouxn, adriens, jawnsy, nimdrak, egoan82, kavishgr, 0xfeeddeadbeef, SE962582C, xgimp, tyler92, and MartinX3 reacted with rocket emoji 👀 6 egoan82, henriqueffc, nimdrak, kavishgr, SE962582C, and MartinX3 reacted with eyes emoji

All reactions

- 👍 22 reactions

- 😄 1 reaction

- 🎉 12 reactions

- ❤️ 8 reactions

- 🚀 11 reactions

- 👀 6 reactions

31 people reacted

## v5.7.0-RC3

 05 Nov 16:45 

[github-actions](https://github.com/apps/github-actions)

[v5.7.0-rc3](https://github.com/containers/podman/tree/v5.7.0-rc3)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[85a6e7f](https://github.com/containers/podman/commit/85a6e7f8d791c40710dbc2378580fd0b82bfa828)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.7.0-RC3](https://github.com/containers/podman/releases/tag/v5.7.0-rc3) Pre-release

Pre-release

### Features

- The remote Podman client and `podman system service` API server now support encrypting connections with TLS and mTLS, including client authentication by certificate ([#24583](https://github.com/containers/podman/issues/24583) ).

- The `podman system connection add` command can now create connections to TCP sockets with TLS and mTLS encryption.

- The `podman run` and `podman create` commands now support two new options, `--creds` and `--cert-dir`, to manage logging into registries to pull images.

- The `podman kube play` and `podman kube down` commands can now accept multiple files as input, creating or removing more than one pod or deployment with the same command ([#26274](https://github.com/containers/podman/blob/v5.7.0-rc3/github.com/containers/podman/issues/26274) ).

- The `podman kube play` command now supports a new option, `--no-pod-prefix`, to disable prefixing container names with pod names. Please note that this can cause pods to fail to create if the pod shares a name with a container ([#26396](https://github.com/containers/podman/issues/26396) ).

- The `podman machine init` command now supports a new option, `--tls-verify`, to control whether the machine image can be pulled from registries without a trusted TLS certificate, with the default being `true` (TLS verification on) ([#26517](https://github.com/containers/podman/issues/26517) ).

- When running the `podman image load` and `podman build` commands against a `podman machine` VM, if the path being loaded or built is shared into the VM, Podman will load it from the VM's filesystem instead of streaming the data through the REST API, improving performance ([#26321](https://github.com/containers/podman/issues/26321) ).

- A default location for container log files when using the `k8s-file` log driver can now be specified with the `log_path` option in `containers.conf`.

- Default flags for the OCI runtime can now be set with the `runtimes_flags` option in `containers.conf`.

- The `podman artifact remove` command can now accept multiple arguments, for example, `podman artifact rm artifact1 artifact2`.

- The `podman wait` command now supports a new option, `--return-on-first`, which causes `podman wait` to return after any  container matches the condition, as opposed to waiting for all  containers to match ([#26691](https://github.com/containers/podman/issues/26691) ).

- The `podman container restore` command now supports a new option, `--tcp-close`, allowing containers with active TCP connections to be restored multiple times.

- Quadlet now features support for a new file type, `.artifact`, allowing OCI artifacts to be managed with Quadlet ([#25778](https://github.com/containers/podman/issues/25778) ).

- Quadlet `.container` files now support a new key, `HttpProxy`, to disable the automatic forwarding of HTTP proxy options from the host into the container ([#26925](https://github.com/containers/podman/issues/26925) ).

- Quadlet `.pod` files now support a new key, `StopTimeout`, to configure the stop timeout for the pod ([#27120](https://github.com/containers/podman/issues/27120) ).

- Quadlet `.build` files now support two new keys, `BuildArg` and `IgnoreFile`, to specify build arguments and an ignore file ([#27065](https://github.com/containers/podman/issues/27065)  and [#27268](https://github.com/containers/podman/issues/27268) ).

- Quadlet `.kube` files now support multiple YAML files in a single `.kube` file.

- Quadlet now supports templated dependencies for volumes and networks ([#25136](https://github.com/containers/podman/issues/25136) ).

- The `podman quadlet install` command now supports a new option, `--replace`, which will replace any existing Quadlet with a conflicting name ([#26930](https://github.com/containers/podman/issues/26930) ).

- The `podman quadlet print` command now has a new alias, `podman quadlet cat` ([#27296](https://github.com/containers/podman/issues/27296) ).

- The remote Podman client's `podman artifact remove` command now supports the `--all` option.

- The `podman artifact add` command now supports a new option, `--replace`, which will replace any existing artifact with the given name ([#27082](https://github.com/containers/podman/issues/27082) ).

- The `podman artifact rm` command now supports a new option, `--ignore`, which will suppress errors when attempting to remove an artifact that does not exist ([#27084](https://github.com/containers/podman/issues/27084) ).

- The `podman artifact list` command now includes artifact creation time in its output ([#27314](https://github.com/containers/podman/issues/27314) ).

- The `podman artifact list --format` option now supports two new format keys, `VirtualSize`, returning the size of the artifact in integer bytes, and `CreatedAt`, returning the time the artifact was created as an RFC3339 timestamp (the existing `Size` and `Created` fields returned human-readable information) ([#27085](https://github.com/containers/podman/issues/27085) ).

- The `podman artifact inspect` command now supports a new option, `--format`, to return specific information about an artifact with user-specified formatting ([#27112](https://github.com/containers/podman/issues/27112) ).

### Changes

- In preparation for a planned removal of the BoltDB database in Podman 6.0, a warning has been added for installations still using BoltDB. These warnings were added in Podman 5.6, but were not visible by default; they now are. They can be suppressed with the `SUPPRESS_BOLTDB_WARNING=true` environment variable.

- A new Windows installer has been introduced with a simpler single MSI architecture that supports both user-scope (no admin required) and machine-scope installations. Note: To use the new installer, users must uninstall existing Podman installations before using the new installer, but all containers, images, machines, and other data will be preserved. The old installer is still provided to ensure backwards compatibility, though it will be removed in a future release ([#22994](https://github.com/containers/podman/issues/22994)  and [#25968](https://github.com/containers/podman/issues/25968) ).

- Podman now requires Go 1.24.

- When the `-p`/`--publish` and `--network=ns:/path` options are used together when creating a container, Podman will not warn that the `-p` option will be ignored as an existing namespace is in use (this has always been the case, but Podman now prints a warning about it) ([#26663](https://github.com/containers/podman/issues/26663) ).

- The `podman stats` command now provides additional information about container resource utilization when run on FreeBSD.

- Shell autocompletion has been enabled for the `--sysctl` option to `podman create` and `podman run`, and the `--interface-name` option to `podman network create`.

- Artifacts created by Podman now include a creation timestamp by default, stored in the `org.opencontainers.image.created` annotation ([#27081](https://github.com/containers/podman/issues/27081) ).

- The `podman inspect` command can now inspect artifacts.

- The `podman artifact add` command can now override the `org.opencontainers.image.title` annotation in created artifacts.

- Podman can now optionally be built with Sequoia-PGP support. When so built, the `--sign-by-sq-fingerprint` option allows signing images using Seqoia-PGP keys.

### Bugfixes

- Fixed a bug where the `--filter ancestor=` option to `podman ps` required complete matches, unlike Docker (which matched substrings) ([#26623](https://github.com/containers/podman/issues/26623) ).

- Fixed a bug where the `--filter label=` option to `podman events` did not support key-only matches (as `podman os --filter label=` does) ([#26702](https://github.com/containers/podman/issues/26702) ).

- Fixed a bug where Quadlet could panic when a `Mount` was given without a `source` being specified.

- Fixed a bug where Quadlet would fail to generate for a `.build` file when a systemd specifier was used in the `[Build]` section ([#26746](https://github.com/containers/podman/issues/26746) ).

- Fixed a bug where the `podman info` command could panic when `/proc/sys/fs/binfmt_misc` was not mounted.

- Fixed a bug where the remote Podman client could lose some initial bytes of output from attach sessions (`podman run`, `podman exec`, `podman attach`) due to a race condition ([#26951](https://github.com/containers/podman/issues/26951) ).

- Fixed a bug where the `podman build` command was ignoring SBOM related options ([#23915](https://github.com/containers/podman/issues/23915) ).

- Fixed a bug where the `--userns=ns:/path` option to `podman create` and `podman run` was broken with runc 1.1.11 and higher ([#27148](https://github.com/containers/podman/issues/27148) ).

- Fixed a bug where `podman machine` on Windows would always re-pull machine images when using the WSL provider, even if an the image had already been pulled and was present on disk.

### API

- Added a new API endpoint to list quadlets (`GET /libpod/quadlets/json`).

- The Compat Inspect endpoint for Images no longer includes the `ContainerConfig` field. To access image configuration, use the `Config` field instead. This matches changes made by Docker in the v1.45 API.

- Fixed a bug where the Stats and Commit endpoints for Containers (compat & libpod), the Push, Commit, Push, and Pull endpoints for Images (compat & libpod), and the Push endpoint for Manifests (libpod) were not returning a `Content-Type` header.

### Misc

- Error messages returned when an incomplete `--device` option (for example `--device /dev/fuse::`) is passed to `podman create` or `podman run` have been improved.

- Updated Buildah to v1.42.0

- Updated the containers/image library to v5.38.0

- Updated the containers/storage library to v1.61.0

- Updated the containers/common library to v0.66.0

- The containers/image, containers/storage, and containers/common libraries are now sourced from the [containers/container-libs](https://github.com/containers/container-libs/)  monorepo.

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 7 tiawl, i0tool5, egoan82, kavishgr, skbrem, chfly2000, and maciejcieslar reacted with thumbs up emoji 🚀 3 i0tool5, egoan82, and kavishgr reacted with rocket emoji

All reactions

- 👍 7 reactions

- 🚀 3 reactions

7 people reacted

## v5.7.0-RC2

 30 Oct 14:34 

[github-actions](https://github.com/apps/github-actions)

[v5.7.0-rc2](https://github.com/containers/podman/tree/v5.7.0-rc2)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[fa892f1](https://github.com/containers/podman/commit/fa892f1df01aacbbc3faf5ec941b39c29e9aa64f)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.7.0-RC2](https://github.com/containers/podman/releases/tag/v5.7.0-rc2) Pre-release

Pre-release

### Features

- The remote Podman client and `podman system service` API server now support encrypting connections with TLS and mTLS, including client authentication by certificate ([#24583](https://github.com/containers/podman/issues/24583) ).

- The `podman system connection add` command can now create connections to TCP sockets with TLS and mTLS encryption.

- The `podman run` and `podman create` commands now support two new options, `--creds` and `--cert-dir`, to manage logging into registries to pull images.

- The `podman kube play` and `podman kube down` commands can now accept multiple files as input, creating or removing more than one pod or deployment with the same command ([#26274](https://github.com/containers/podman/blob/v5.7.0-rc2/github.com/containers/podman/issues/26274) ).

- The `podman kube play` command now supports a new option, `--no-pod-prefix`, to disable prefixing container names with pod names. Please note that this can cause pods to fail to create if the pod shares a name with a container ([#26396](https://github.com/containers/podman/issues/26396) ).

- The `podman machine init` command now supports a new option, `--tls-verify`, to control whether the machine image can be pulled from registries without a trusted TLS certificate, with the default being `true` (TLS verification on) ([#26517](https://github.com/containers/podman/issues/26517) ).

- When running the `podman image load` and `podman build` commands against a `podman machine` VM, if the path being loaded or built is shared into the VM, Podman will load it from the VM's filesystem instead of streaming the data through the REST API, improving performance ([#26321](https://github.com/containers/podman/issues/26321) ).

- A default location for container log files when using the `k8s-file` log driver can now be specified with the `log_path` option in `containers.conf`.

- Default flags for the OCI runtime can now be set with the `runtimes_flags` option in `containers.conf`.

- The `podman artifact remove` command can now accept multiple arguments, for example, `podman artifact rm artifact1 artifact2`.

- The `podman wait` command now supports a new option, `--return-on-first`, which causes `podman wait` to return after any  container matches the condition, as opposed to waiting for all  containers to match ([#26691](https://github.com/containers/podman/issues/26691) ).

- The `podman container restore` command now supports a new option, `--tcp-close`, allowing containers with active TCP connections to be restored multiple times.

- Quadlet now features support for a new file type, `.artifact`, allowing OCI artifacts to be managed with Quadlet ([#25778](https://github.com/containers/podman/issues/25778) ).

- Quadlet `.container` files now support a new key, `HttpProxy`, to disable the automatic forwarding of HTTP proxy options from the host into the container ([#26925](https://github.com/containers/podman/issues/26925) ).

- Quadlet `.pod` files now support a new key, `StopTimeout`, to configure the stop timeout for the pod ([#27120](https://github.com/containers/podman/issues/27120) ).

- Quadlet `.build` files now support two new keys, `BuildArg` and `IgnoreFile`, to specify build arguments and an ignore file ([#27065](https://github.com/containers/podman/issues/27065)  and [#27268](https://github.com/containers/podman/issues/27268) ).

- Quadlet `.kube` files now support multiple YAML files in a single `.kube` file.

- Quadlet now supports templated dependencies for volumes and networks ([#25136](https://github.com/containers/podman/issues/25136) ).

- The `podman quadlet install` command now supports a new option, `--replace`, which will replace any existing Quadlet with a conflicting name ([#26930](https://github.com/containers/podman/issues/26930) ).

- The `podman quadlet print` command now has a new alias, `podman quadlet cat` ([#27296](https://github.com/containers/podman/issues/27296) ).

- The remote Podman client's `podman artifact remove` command now supports the `--all` option.

- The `podman artifact add` command now supports a new option, `--replace`, which will replace any existing artifact with the given name ([#27082](https://github.com/containers/podman/issues/27082) ).

- The `podman artifact rm` command now supports a new option, `--ignore`, which will suppress errors when attempting to remove an artifact that does not exist ([#27084](https://github.com/containers/podman/issues/27084) ).

- The `podman artifact list` command now includes artifact creation time in its output ([#27314](https://github.com/containers/podman/issues/27314) ).

- The `podman artifact list --format` option now supports two new format keys, `VirtualSize`, returning the size of the artifact in integer bytes, and `CreatedAt`, returning the time the artifact was created as an RFC3339 timestamp (the existing `Size` and `Created` fields returned human-readable information) ([#27085](https://github.com/containers/podman/issues/27085) ).

- The `podman artifact inspect` command now supports a new option, `--format`, to return specific information about an artifact with user-specified formatting ([#27112](https://github.com/containers/podman/issues/27112) ).

### Changes

- In preparation for a planned removal of the BoltDB database in Podman 6.0, a warning has been added for installations still using BoltDB. These warnings were added in Podman 5.6, but were not visible by default; they now are. They can be suppressed with the `SUPPRESS_BOLTDB_WARNING=true` environment variable.

- A new Windows installer has been introduced with a simpler single MSI architecture that supports both user-scope (no admin required) and machine-scope installations. Note: To use the new installer, users must uninstall existing Podman installations before using the new installer, but all containers, images, machines, and other data will be preserved. The old installer is still provided to ensure backwards compatibility, though it will be removed in a future release ([#22994](https://github.com/containers/podman/issues/22994)  and [#25968](https://github.com/containers/podman/issues/25968) ).

- Podman now requires Go 1.24.

- When the `-p`/`--publish` and `--network=ns:/path` options are used together when creating a container, Podman will not warn that the `-p` option will be ignored as an existing namespace is in use (this has always been the case, but Podman now prints a warning about it) ([#26663](https://github.com/containers/podman/issues/26663) ).

- The `podman stats` command now provides additional information about container resource utilization when run on FreeBSD.

- Shell autocompletion has been enabled for the `--sysctl` option to `podman create` and `podman run`, and the `--interface-name` option to `podman network create`.

- Artifacts created by Podman now include a creation timestamp by default, stored in the `org.opencontainers.image.created` annotation ([#27081](https://github.com/containers/podman/issues/27081) ).

- The `podman inspect` command can now inspect artifacts.

- The `podman artifact add` command can now override the `org.opencontainers.image.title` annotation in created artifacts.

- Podman can now optionally be built with Sequoia-PGP support. When so built, the `--sign-by-sq-fingerprint` option allows signing images using Seqoia-PGP keys.

### Bugfixes

- Fixed a bug where the `--filter ancestor=` option to `podman ps` required complete matches, unlike Docker (which matched substrings) ([#26623](https://github.com/containers/podman/issues/26623) ).

- Fixed a bug where the `--filter label=` option to `podman events` did not support key-only matches (as `podman os --filter label=` does) ([#26702](https://github.com/containers/podman/issues/26702) ).

- Fixed a bug where Quadlet could panic when a `Mount` was given without a `source` being specified.

- Fixed a bug where Quadlet would fail to generate for a `.build` file when a systemd specifier was used in the `[Build]` section ([#26746](https://github.com/containers/podman/issues/26746) ).

- Fixed a bug where the `podman info` command could panic when `/proc/sys/fs/binfmt_misc` was not mounted.

- Fixed a bug where the remote Podman client could lose some initial bytes of output from attach sessions (`podman run`, `podman exec`, `podman attach`) due to a race condition ([#26951](https://github.com/containers/podman/issues/26951) ).

- Fixed a bug where the `podman build` command was ignoring SBOM related options ([#23915](https://github.com/containers/podman/issues/23915) ).

- Fixed a bug where the `--userns=ns:/path` option to `podman create` and `podman run` was broken with runc 1.1.11 and higher ([#27148](https://github.com/containers/podman/issues/27148) ).

### API

- Added a new API endpoint to list quadlets (`GET /libpod/quadlets/json`).

- The Compat Inspect endpoint for Images no longer includes the `ContainerConfig` field. To access image configuration, use the `Config` field instead. This matches changes made by Docker in the v1.45 API.

- Fixed a bug where the Stats and Commit endpoints for Containers (compat & libpod), the Push, Commit, Push, and Pull endpoints for Images (compat & libpod), and the Push endpoint for Manifests (libpod) were not returning a `Content-Type` header.

### Misc

- Error messages returned when an incomplete `--device` option (for example `--device /dev/fuse::`) is passed to `podman create` or `podman run` have been improved.

- Updated Buildah to v1.42.0

- Updated the containers/image library to v5.38.0

- Updated the containers/storage library to v1.61.0

- Updated the containers/common library to v0.66.0

- The containers/image, containers/storage, and containers/common libraries are now sourced from the [containers/container-libs](https://github.com/containers/container-libs/)  monorepo.

Assets 17

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 7 xxlcursor, tiawl, dushaoshuai, i0tool5, Hafikan, DyBat, and chfly2000 reacted with thumbs up emoji 🚀 9 larouxn, danielgospodinow, showmidelo, nimdrak, kavishgr, egoan82, francoism90, d0vi, and i0tool5 reacted with rocket emoji

All reactions

- 👍 7 reactions

- 🚀 9 reactions

15 people reacted

## v5.6.2

 30 Sep 19:42 

[github-actions](https://github.com/apps/github-actions)

[v5.6.2](https://github.com/containers/podman/tree/v5.6.2)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/ashley-cui](https://github.com/ashley-cui)[ashley-cui](https://github.com/ashley-cui)  Ashley Cui 

GPG key ID: 502E08DB0BBF8EEE

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[9dd5e1e](https://github.com/containers/podman/commit/9dd5e1ed33830612bc200d7a13db00af6ab865a4)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/ashley-cui](https://github.com/ashley-cui)[ashley-cui](https://github.com/ashley-cui)  Ashley Cui 

GPG key ID: 502E08DB0BBF8EEE

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.6.2](https://github.com/containers/podman/releases/tag/v5.6.2)

### Bugfixes

- Fixed a bug where stopping the `podman machine start` command with SIGPIPE could result in machine state being stuck as "Starting" ([#26949](https://github.com/containers/podman/issues/26949) ).

- Fixed a bug where `podman build` would fail with a permissions error when building Containerfiles using a non-root user and cache mounts ([#27044](https://github.com/containers/podman/issues/27044) ).

### Misc

- Updated Buildah to v1.41.5

Assets 15

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 15 egoan82, tiawl, behouba, YardRat0117, i0tool5, SE962582C, chfly2000, maciejcieslar, ntserver2003, josecar24, and 5 more reacted with thumbs up emoji 😄 1 amonware reacted with laugh emoji ❤️ 10 larouxn, Stensel8, egoan82, SE962582C, i0tool5, yuhongherald, mike-weiner, amonware, xgimp, and bagasstrongman reacted with heart emoji

All reactions

- 👍 15 reactions

- 😄 1 reaction

- ❤️ 10 reactions

20 people reacted

## v5.6.1

 04 Sep 20:55 

[github-actions](https://github.com/apps/github-actions)

[v5.6.1](https://github.com/containers/podman/tree/v5.6.1)

 This tag was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

``[1e2b231](https://github.com/containers/podman/commit/1e2b2315150b2ffa0971596fb5da8cd83f3ce0e1)

 This commit was signed with the committer’s verified signature . The key has expired. 

[https://github.com/mheon](https://github.com/mheon)[mheon](https://github.com/mheon)  Matt Heon 

GPG key ID: 5A0F5FA1CEF5C874

Expired

Verified 

[Learn about vigilant mode](https://docs.github.com/github/authenticating-to-github/displaying-verification-statuses-for-all-of-your-commits) . 

Compare

#  Choose a tag to compare 

## Sorry, something went wrong.

 Filter 

Loading

## Sorry, something went wrong.

###  Uh oh! 

There was an error while loading. Please reload this page .

## No results found

[View all tags](https://github.com/containers/podman/tags)

[v5.6.1](https://github.com/containers/podman/releases/tag/v5.6.1)

### Security

- This release addresses [CVE-2025-9566](https://github.com/advisories/GHSA-wp3j-xq48-xpjw) , where Kubernetes YAML run by `podman play kube` containing `ConfigMap` and `Secret` volumes can use crafted symlinks to overwrite content on the host.

### Bugfixes

- Fixed a bug where network creation and removal events were displayed incorrectly when the `journald` events driver was in use.

- Fixed a bug where the `--security-opt seccomp=unconfined` option was broken on Windows ([#26855](https://github.com/containers/podman/issues/26855) ).

- Fixed a bug where containers created with a name longer than 64 characters, no explicit hostname, the the `container_name_as_hostname` option in `containers.conf` set to `true` would fail to start.

- Fixed a bug where Podman would fail to start containers when runc 1.3.0 or later was used as the OCI runtime ([#26938](https://github.com/containers/podman/issues/26938) ).

### Misc

- Adjusted the systemd-tmpfiles script to recursively remove temporary files directories placed in `/tmp`, ensuring proper operation of Podman after a reboot if `/tmp` is not a tmpfs.

- Updated Buildah to v1.41.4

- Updated the containers/storage to v1.59.1

- Updated the containers/common library to v0.64.2

Assets 15

Loading

###  Uh oh! 

There was an error while loading. Please reload this page .

👍 13 egoan82, eeliu, dushaoshuai, tiawl, chfly2000, gorsing, yasershahi, SebatinCx, SE962582C, gabaaa1, and 3 more reacted with thumbs up emoji ❤️ 7 larouxn, chr0n1x, gabrielluizsf, gorsing, SE962582C, campbell-frost, and amonware reacted with heart emoji

All reactions

- 👍 13 reactions

- ❤️ 7 reactions

17 people reacted

Previous 1[2](https://github.com/containers/podman/releases?page=2)[3](https://github.com/containers/podman/releases?page=3)[4](https://github.com/containers/podman/releases?page=4)[5](https://github.com/containers/podman/releases?page=5) …[23](https://github.com/containers/podman/releases?page=23)[24](https://github.com/containers/podman/releases?page=24)[Next](https://github.com/containers/podman/releases?page=2)

Previous[Next](https://github.com/containers/podman/releases?page=2)

 You can’t perform that action at this time.
