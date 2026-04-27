<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-pause.1.html
retrieved: 2026-04-26T20:16:06.271735+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-pause.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-pause - Pause one or more pods

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod pause** \[_options_\] _pod_ …

# DESCRIPTION[¶](#description "Link to this heading")

Pauses all the running processes in the containers of one or more pods. You may use pod IDs or names as input.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Pause all pods.

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, pause the last created pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

# EXAMPLES[¶](#examples "Link to this heading")

Pause a pod with a given name:

$ podman pod pause mywebserverpod

Pause a pod with a given ID:

$ podman pod pause 860a4b23

Pause all pods

$ podman pod pause --all
817973d45404da08f1fe393a13c8eeb0948f4a259d8835f083370b4a63cb0431
0793d692719c8ef1f983fd29d7568e817c5a8e865e2b3925201a75dce24cfe80

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **[podman-pod-unpause(1)](https://docs.podman.io/en/latest/markdown/podman-pod-unpause.1.html)**, **[podman-pause(1)](https://docs.podman.io/en/latest/markdown/podman-pause.1.html)**

# HISTORY[¶](#history "Link to this heading")

July 2018, Originally compiled by Peter Hunt [pehunt@redhat.com](mailto:pehunt%40redhat.com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-pause.1.md.txt)
