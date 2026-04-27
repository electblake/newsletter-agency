<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-stats.1.html
retrieved: 2026-04-26T20:16:07.511726+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-stats.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-stats - Display a live stream of resource usage stats for containers in one or more pods

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod stats** \[_options_\] \[_pod_\]

# DESCRIPTION[¶](#description "Link to this heading")

Display a live stream of containers in one or more pods resource usage statistics. Running rootless is only supported on cgroups v2.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Show all containers. Only running containers are shown by default

## **\--format**\=_template_[¶](#format-template "Link to this heading")

Pretty-print container statistics to JSON or using a Go template

Valid placeholders for the Go template are listed below:

| **Placeholder** | **Description**    |
| --------------- | ------------------ |
| .BlockIO        | Block IO           |
| .CID            | Container ID       |
| .CPU            | CPU percentage     |
| .Mem            | Memory percentage  |
| .MemUsage       | Memory usage       |
| .MemUsageBytes  | Memory usage (IEC) |
| .Name           | Container Name     |
| .NetIO          | Network IO         |
| .PIDS           | Number of PIDs     |
| .Pod            | Pod ID             |

When using a Go template, precede the format with `table` to print headers.

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--no-reset**[¶](#no-reset "Link to this heading")

Do not clear the terminal/screen in between reporting intervals

## **\--no-stream**[¶](#no-stream "Link to this heading")

Disable streaming pod stats and only pull the first result, default setting is false

# EXAMPLES[¶](#examples "Link to this heading")

List statistics about all pods without streaming:

# podman pod stats -a --no-stream
ID             NAME              CPU %   MEM USAGE / LIMIT   MEM %   NET IO    BLOCK IO   PIDS
a9f807ffaacd   frosty_hodgkin    --      3.092MB / 16.7GB    0.02%   -- / --   -- / --    2
3b33001239ee   sleepy_stallman   --      -- / --             --      -- / --   -- / --    --

List statistics about specified pod without streaming:

# podman pod stats --no-stream a9f80
ID             NAME             CPU %   MEM USAGE / LIMIT   MEM %   NET IO    BLOCK IO   PIDS
a9f807ffaacd   frosty_hodgkin   --      3.092MB / 16.7GB    0.02%   -- / --   -- / --    2

List statistics about specified pod in JSON format without streaming:

# podman pod stats --no-stream --format=json a9f80
[
    {
        "id": "a9f807ffaacd",
        "name": "frosty_hodgkin",
        "cpu_percent": "--",
        "mem_usage": "3.092MB / 16.7GB",
        "mem_percent": "0.02%",
        "netio": "-- / --",
        "blocki": "-- / --",
        "pids": "2"
    }
]

List selected statistics formatted in a table about specified pod:

# podman pod stats --no-stream --format "table {{.ID}} {{.Name}} {{.MemUsage}}" 6eae
ID             NAME           MEM USAGE / LIMIT
6eae9e25a564   clever_bassi   3.031MB / 16.7GB

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**

# HISTORY[¶](#history "Link to this heading")

February 2019, Originally compiled by Dan Walsh [dwalsh@redhat.com](mailto:dwalsh%40redhat.com)

# [Podman](https://docs.podman.io/en/latest/index.html)

### Navigation

Contents:

* [Introduction](https://docs.podman.io/en/latest/Introduction.html)
* [Commands](https://docs.podman.io/en/latest/Commands.html)
* [Reference](https://docs.podman.io/en/latest/Reference.html)
* [Tutorials](https://docs.podman.io/en/latest/Tutorials.html)
* [Search](https://docs.podman.io/en/latest/Search.html)
* [Podman Python](https://podman-py.readthedocs.io/en/latest/)

### Related Topics

* [Documentation overview](https://docs.podman.io/en/latest/index.html)

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-stats.1.md.txt)
