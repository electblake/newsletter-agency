<!--
source: https://docs.docker.com/reference/cli/docker/container/start/
retrieved: 2026-04-26T20:21:24.114241+00:00
final_url: https://docs.docker.com/reference/cli/docker/container/start/
content_type: text/markdown
-->

# docker container start

**Description:** Start one or more stopped containers

**Usage:** `docker container start [OPTIONS] CONTAINER [CONTAINER...]`

**Aliases:** `docker start`








## Description

Start one or more stopped containers


## Options

| Option | Default | Description |
|--------|---------|-------------|
| `-a`, `--attach` |  |  Attach STDOUT/STDERR and forward signals |
| `--checkpoint` |  |  **experimental (daemon)** Restore from this checkpoint |
| `--checkpoint-dir` |  |  **experimental (daemon)** Use a custom checkpoint storage directory |
| `--detach-keys` |  |  Override the key sequence for detaching a container |
| `-i`, `--interactive` |  |  Attach container's STDIN |



## Examples

```console
$ docker start my_container
```
