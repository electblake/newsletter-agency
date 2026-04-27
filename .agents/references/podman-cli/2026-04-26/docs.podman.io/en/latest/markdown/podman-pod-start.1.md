<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-start.1.html
retrieved: 2026-04-26T20:16:07.253957+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-start.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-start - Start one or more pods

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod start** \[_options_\] _pod_ …

# DESCRIPTION[¶](#description "Link to this heading")

Start containers in one or more pods. You may use pod IDs or names as input. The pod must have a container attached to be started.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Starts all pods

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--pod-id-file**\=_file_[¶](#pod-id-file-file "Link to this heading")

Read pod ID from the specified _file_ and start the pod. Can be specified multiple times.

# EXAMPLE[¶](#example "Link to this heading")

Start pod with a given name:

podman pod start mywebserverpod

Start pods with given IDs:

podman pod start 860a4b23 5421ab4

Start the latest pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):

podman pod start --latest

Start all pods:

podman pod start --all

Start pod using ID specified in a given file:

podman pod start --pod-id-file /path/to/id/file

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **[podman-pod-stop(1)](https://docs.podman.io/en/latest/markdown/podman-pod-stop.1.html)**

# HISTORY[¶](#history "Link to this heading")

July 2018, Adapted from podman start man page by Peter Hunt [pehunt@redhat.com](mailto:pehunt%40redhat.com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-start.1.md.txt)
