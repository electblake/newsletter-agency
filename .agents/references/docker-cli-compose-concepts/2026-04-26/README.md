# Docker CLI, Compose, And Concepts

- Topic: `docker-cli-compose-concepts`
- Capture Date: `2026-04-26`
- Scope: Official Docker documentation for Docker CLI, Docker Compose CLI, Compose file syntax, Dockerfile syntax, containers, images, registries, volumes, bind mounts, networks, rootless mode, build workflows, and release/version context.

## Use This Bundle

Start with `RESEARCH_SUMMARY.md` for the agent-facing working guide, then use `REFERENCE_INDEX.md` to find mirrored source pages.

High-signal references:

- `docs.docker.com/reference/cli/docker/index.md`: base `docker` CLI reference.
- `docs.docker.com/reference/cli/docker/container/index.md`: `docker container` command group.
- `docs.docker.com/reference/cli/docker/container/run/index.md`: `docker container run` options.
- `docs.docker.com/reference/cli/docker/image/index.md`: image command group.
- `docs.docker.com/reference/cli/docker/buildx/build/index.md`: Buildx build reference.
- `docs.docker.com/reference/dockerfile/index.md`: Dockerfile reference.
- `docs.docker.com/reference/cli/docker/compose/index.md`: base `docker compose` CLI reference.
- `docs.docker.com/reference/compose-file/index.md`: Compose file reference.
- `docs.docker.com/compose/intro/compose-application-model/index.md`: how Compose models applications.
- `docs.docker.com/get-started/docker-concepts/`: official concept pages for containers, images, registries, ports, data persistence, bind mounts, image layers, Dockerfiles, and multi-container apps.
- `docs.docker.com/engine/storage/volumes/index.md` and `docs.docker.com/engine/storage/bind-mounts/index.md`: persistent data references.
- `docs.docker.com/engine/network/index.md` and `docs.docker.com/engine/network/drivers/bridge/index.md`: Docker networking references.
- `docs.docker.com/engine/security/rootless/index.md`: rootless Docker Engine.
- `docs.docker.com/engine/release-notes/29/index.md`: Docker Engine 29 release notes.
- `github.com/docker/compose/releases.md`: Docker Compose release context.

## Agent Notes

- Prefer `docker compose` over legacy `docker-compose` unless the installed runtime only exposes the legacy binary.
- Check the installed versions before using recently added flags: `docker version`, `docker info`, `docker compose version`, and `docker buildx version`.
- Use exact command reference pages when choosing flags; Docker commands have many options with platform and daemon constraints.
- Treat destructive cleanup commands as explicit user-intent operations: `docker system prune`, `docker container rm`, `docker image rm`, `docker volume rm`, `docker network rm`, and `docker compose down --volumes`.
- Do not silently switch to Podman or another runtime if Docker is required. Fail fast with a clear dependency/configuration error.
