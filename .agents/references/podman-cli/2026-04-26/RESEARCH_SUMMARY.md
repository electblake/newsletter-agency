# Research Summary

- Research Date: `2026-04-26`
- Official Version Context: `v5.8.2` is marked `Latest` on the official `containers/podman` GitHub releases page captured on 2026-04-26; the release page lists `14 Apr 17:56` for `v5.8.2`.
- Official Sources Used:
  - `https://docs.podman.io/en/latest/markdown/podman.1.html`
  - `https://docs.podman.io/en/latest/markdown/podman-pod.1.html` plus every listed `podman pod` subcommand manpage.
  - Official `docs.podman.io` manpages for build/run/create/start/stop/restart/rm/ps/logs/exec/inspect/images/pull/push/tag/rmi/network/volume/kube/quadlet/systemd/machine/compose.
  - Official `containers/podman` repository README, tutorials, troubleshooting guide, and GitHub release pages.

## Core CLI Model

Podman is a daemonless CLI for managing OCI pods, containers, images, volumes, and networks. The top-level manpage describes it as Docker-CLI comparable and notes that most commands can run as a regular user. It uses Buildah internally for image builds, and Buildah and Podman share image storage but not container storage.

Use `podman --help`, `podman <command> --help`, and the mirrored manpages for exact flags. Before using a recently added option, check the target runtime with:

```powershell
podman version
podman info
```

## Common Workflows

- Build an image: `podman build -t localhost/name:tag -f Containerfile .`
- Run a foreground test container: `podman run --rm -it IMAGE COMMAND`
- Run a detached service: `podman run -d --name NAME -p HOST:CONTAINER IMAGE`
- List containers: `podman ps` or `podman ps -a`
- Inspect state: `podman inspect NAME`
- Show logs: `podman logs NAME` or `podman logs -f NAME`
- Enter a running container: `podman exec -it NAME sh`
- Stop/start/restart: `podman stop NAME`, `podman start NAME`, `podman restart NAME`
- Remove a stopped container: `podman rm NAME`
- Pull/tag/push images: `podman pull IMAGE`, `podman tag SRC DEST`, `podman push DEST`
- Remove images only with explicit intent: `podman rmi IMAGE`

## Pod Workflows

The `podman pod` family includes `clone`, `create`, `exists`, `inspect`, `kill`, `logs`, `pause`, `prune`, `ps`, `restart`, `rm`, `start`, `stats`, `stop`, `top`, and `unpause`.

Practical sequence:

```powershell
podman pod create --name app-pod -p 8080:8080
podman run -d --pod app-pod --name app localhost/app:dev
podman pod ps
podman pod logs app-pod
podman pod stop app-pod
podman pod start app-pod
podman pod rm app-pod
```

Important pod behavior from official troubleshooting: if a container runs inside a pod, publish ports on the pod, not on the individual container, because the containers share the pod network namespace.

## Services And Best Practices

- Prefer rootless Podman where possible; rootless setup depends on `/etc/subuid`, `/etc/subgid`, `newuidmap`, and `newgidmap`.
- For Linux hosts, use Quadlet/systemd for long-running services. The top-level manpage explicitly points to `podman-quadlet(1)` and `podman-systemd.unit(5)` for declarative management of containers, pods, volumes, networks, and images.
- For Windows and macOS, use `podman machine` and check `podman machine` docs before assuming local Linux behavior.
- For Compose workloads, `podman compose` delegates to an external compose provider; check the compose manpage and installed provider before using it.
- For Kubernetes YAML workflows, use `podman kube` docs and verify generated or provided YAML before applying it.
- For rootless detached containers that must survive logout, review the rootless tutorial and troubleshooting notes around systemd linger.

## Compatibility Notes

- Match documentation to the installed runtime. This bundle mirrors `en/latest` docs and current official release context as of 2026-04-26.
- Remote Podman clients on Windows/macOS and Linux remote connections do not support every local-only option. The relevant manpages call out remote-client exceptions.
- Rootless mode has filesystem and networking constraints; NFS and other distributed filesystems are called out as problematic for rootless storage.
- Some resource limit flags are not supported on cgroups v1 rootless systems.
- `podman build` uses Buildah internally, so build behavior may overlap with Buildah docs and storage.

## Safety Notes For Agents

- Do not run pruning or removal commands without explicit user approval: `podman system prune`, `podman pod prune`, `podman rm`, `podman rmi`, `podman volume rm`, `podman network rm`.
- Do not silently switch to Docker commands if Podman is missing. Fail fast with a clear dependency/configuration error.
- Do not assume registry authentication or push targets; inspect `podman login`/auth configuration only when the user asks.
- Prefer fully qualified image names for reproducible automation, and pin tags or digests when stability matters.
