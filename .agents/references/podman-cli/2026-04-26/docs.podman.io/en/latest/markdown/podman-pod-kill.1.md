<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-kill.1.html
retrieved: 2026-04-26T20:16:05.937226+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-kill.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-kill - Kill the main process of each container in one or more pods

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod kill** \[_options_\] _pod_ …

# DESCRIPTION[¶](#description "Link to this heading")

The main process of each container inside the pods specified is sent SIGKILL, or any signal specified with option --signal.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Sends signal to all containers associated with a pod.

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--signal**, **\-s**\=**signal**[¶](#signal-s-signal "Link to this heading")

Signal to send to the containers in the pod. For more information on Linux signals, refer to _signal(7)_. The default is **SIGKILL**.

# EXAMPLE[¶](#example "Link to this heading")

Kill pod with a given name:

podman pod kill mywebserver

Kill pod with a given ID:

podman pod kill 860a4b23

Terminate pod by sending `TERM` signal:

podman pod kill --signal TERM 860a4b23

Kill the latest pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):

podman pod kill --latest

Terminate all pods by sending `KILL` signal:

podman pod kill --all

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **[podman-pod-stop(1)](https://docs.podman.io/en/latest/markdown/podman-pod-stop.1.html)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-kill.1.md.txt)
