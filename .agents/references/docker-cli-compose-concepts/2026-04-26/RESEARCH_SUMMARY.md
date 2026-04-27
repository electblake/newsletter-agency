# Research Summary

- Research Date: `2026-04-26`
- Official Version Context:
  - Docker Engine release notes redirected to version `29`; the captured page lists `29.4.1` dated `2026-04-20` as the latest Engine 29 entry.
  - The captured Docker Compose release page marks `v5.1.3` as `Latest`, dated `15 Apr 14:31`, with source archives timestamped `2026-04-15T13:47:03Z`.
- Official Sources Used:
  - `https://docs.docker.com/reference/`
  - `https://docs.docker.com/reference/cli/docker/`
  - `https://docs.docker.com/reference/cli/docker/compose/`
  - `https://docs.docker.com/reference/compose-file/`
  - `https://docs.docker.com/reference/dockerfile/`
  - Official Docker concepts, Engine storage, networking, rootless, and release-note pages.
  - Official Docker GitHub release pages for `docker/cli` and `docker/compose`.
  - `https://docs.docker.com/llms.txt`, preserved as `docs.docker.com/llms.md`.

## Core Docker Model

Docker uses a client/server model: the `docker` CLI talks to a Docker daemon/Engine, which manages containers, images, networks, volumes, and build operations. An image is a packaged filesystem plus metadata; a container is a runnable instance of an image; registries distribute images; volumes and bind mounts persist or share data; networks connect containers to each other and to hosts.

Before using version-sensitive commands, verify the installed runtime:

```powershell
docker version
docker info
docker compose version
docker buildx version
```

## Common Docker CLI Workflows

- Build an image: `docker build -t local/name:tag .`
- Build with Buildx: `docker buildx build -t local/name:tag .`
- Run a temporary foreground container: `docker run --rm -it IMAGE COMMAND`
- Run a detached service: `docker run -d --name NAME -p HOST_PORT:CONTAINER_PORT IMAGE`
- List containers: `docker ps` or `docker container ls -a`
- Inspect container/image state: `docker inspect NAME_OR_ID`
- Show logs: `docker logs NAME` or `docker logs -f NAME`
- Execute inside a running container: `docker exec -it NAME sh`
- Stop/start/restart: `docker stop NAME`, `docker start NAME`, `docker restart NAME`
- Remove stopped containers: `docker rm NAME`
- Pull/tag/push images: `docker pull IMAGE`, `docker tag SRC DEST`, `docker push DEST`
- Remove images only with explicit intent: `docker image rm IMAGE`

Prefer the `docker container ...`, `docker image ...`, `docker network ...`, and `docker volume ...` command-group references for exact flags; short aliases like `docker ps` and `docker rm` are common but less explicit in scripts.

## Docker Compose Workflows

Compose defines and runs multi-container applications with `compose.yaml` or `docker-compose.yaml`. The base `docker compose` docs state that Compose searches the working directory and parent directories for those files when `-f` is not supplied.

Practical sequence:

```powershell
docker compose config
docker compose up -d --build
docker compose ps
docker compose logs -f
docker compose exec SERVICE sh
docker compose stop
docker compose start
docker compose down
```

Use `docker compose down --volumes` only when the user explicitly wants named volumes removed. Use `docker compose rm` for stopped service containers. Use `docker compose run --rm SERVICE COMMAND` for one-off tasks.

Compose project naming precedence is documented in the `docker compose` reference: command-line `-p`, `COMPOSE_PROJECT_NAME`, top-level `name:`, project directory basename, then current directory basename. Profiles can be enabled with `--profile` or `COMPOSE_PROFILES`.

## Compose File Guidance

Core Compose file sections mirrored here:

- `services`: containers and service-level configuration.
- `networks`: app networks and driver configuration.
- `volumes`: named volumes and persistent data.
- `configs` and `secrets`: configuration and sensitive data abstractions.
- `merge`: how multiple Compose files combine.

Use `docker compose config` before running a stack to render the effective configuration and catch interpolation/merge issues.

## Dockerfile And Build Guidance

Use the Dockerfile reference for exact instruction syntax. The concepts pages cover image layers, Dockerfile basics, build cache, multi-stage builds, and image publishing.

Practical build guidance for agents:

- Keep build contexts small with `.dockerignore`.
- Pin base image tags or digests when reproducibility matters.
- Prefer multi-stage builds to keep runtime images smaller.
- Avoid putting secrets in Dockerfiles, build args, image layers, or Compose files.
- Use `docker buildx build` when multi-platform output, cache configuration, or advanced BuildKit features are required.

## Storage And Networking

Use named volumes for Docker-managed persistent data and bind mounts when a host path must be shared into the container. The Engine storage docs distinguish these behaviors and should be checked before changing data paths.

For networking:

- Publishing ports maps host ports to container ports with `-p` or Compose `ports:`.
- User-defined bridge networks are preferred over the default bridge for app stacks.
- Compose creates a project network by default unless configured otherwise.
- Check the network docs before using custom bridge, host, overlay, IPv6, or driver-specific options.

## Compatibility Notes

- Docker Desktop, Docker Engine on Linux, Docker Engine on Windows, and remote contexts can differ. Verify `docker context ls` and `docker info` when behavior depends on the target daemon.
- Docker Compose V2 is exposed as `docker compose`; legacy `docker-compose` may exist separately and should not be assumed equivalent without checking versions.
- Rootless Docker Engine has setup and runtime constraints; use `engine/security/rootless/index.md` before recommending it.
- Release notes are time-sensitive. This bundle records Docker Engine `29.4.1` and Docker Compose `v5.1.3` context as observed on `2026-04-26`.

## Safety Notes For Agents

- Do not run destructive cleanup without explicit user approval: `docker system prune`, `docker image prune`, `docker volume prune`, `docker network prune`, `docker compose down --volumes`, `docker rm`, `docker image rm`, `docker volume rm`, `docker network rm`.
- Do not print registry credentials, Docker config auth content, tokens, or private image names unless the user explicitly asks and it is safe to show.
- Do not assume Docker Hub authentication, registry permissions, or push targets. Use `docker login`/registry guidance only when requested.
- If Docker or Compose is missing, fail fast with a clear install/configuration error instead of switching runtimes.
