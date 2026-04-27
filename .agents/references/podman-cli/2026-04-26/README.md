# podman-cli

- Topic: `podman-cli`
- Capture Date: `2026-04-26`
- Scope: Official Podman CLI documentation for pods, containers, images, networks, volumes, machine setup, Compose provider integration, Kubernetes YAML, Quadlet/systemd units, rootless operation, troubleshooting, and release notes.

## Use This Bundle

Start with `RESEARCH_SUMMARY.md` for agent-facing workflow guidance, then use `REFERENCE_INDEX.md` to jump into mirrored official pages.

Primary references:

- `docs.podman.io/en/latest/markdown/podman.1.md`: top-level Podman CLI behavior, global options, remote access, rootless notes, environment variables, and command index.
- `docs.podman.io/en/latest/markdown/podman-pod.1.md`: complete `podman pod` command family.
- `docs.podman.io/en/latest/markdown/podman-run.1.md`, `podman-build.1.md`, `podman-start.1.md`, `podman-stop.1.md`, `podman-rm.1.md`: common container lifecycle and image build workflows.
- `docs.podman.io/en/latest/markdown/podman-quadlet.1.md` and `podman-systemd.unit.5.md`: preferred declarative systemd/Quadlet management.
- `raw.githubusercontent.com/containers/podman/main/troubleshooting.md` and `docs/tutorials/rootless_tutorial.md`: official upstream troubleshooting and rootless setup details.
- `github.com/containers/podman/releases.md`: official release page captured to identify current version context.

## Agent Notes

- Prefer exact mirrored manpages over memory when choosing flags.
- Check the user's installed version with `podman version` before relying on a latest-only option.
- For long-running local services, prefer Quadlet/systemd references instead of ad hoc restart scripts.
- For pods, publish ports on the pod (`podman pod create -p ...`) rather than on containers joined to that pod.
- Treat destructive commands such as `podman rm`, `podman rmi`, `podman pod rm`, `podman system prune`, and `podman pod prune` as explicit user-intent operations.
