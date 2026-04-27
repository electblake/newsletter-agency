<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-rm.1.html
retrieved: 2026-04-26T20:16:07.039236+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-rm.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-rm - Remove one or more stopped pods and containers

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod rm** \[_options_\] _pod_

# DESCRIPTION[¶](#description "Link to this heading")

**podman pod rm** removes one or more stopped pods and their containers from the host. The pod name or ID can be used. The -f option stops all containers and then removes them before removing the pod. If all containers added by the user are in an exited state, the pod is removed.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Remove all pods. Can be used in conjunction with -f as well.

## **\--force**, **\-f**[¶](#force-f "Link to this heading")

Stop running containers and delete all stopped containers before removal of pod.

## **\--ignore**, **\-i**[¶](#ignore-i "Link to this heading")

Ignore errors when specified pods are not in the container store. A user might have decided to manually remove a pod which leads to a failure during the ExecStop directive of a systemd service referencing that pod.

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--pod-id-file**\=_file_[¶](#pod-id-file-file "Link to this heading")

Read pod ID from the specified _file_ and rm the pod. Can be specified multiple times.

If specified, the pod-id-file is removed along with the pod.

## **\--time**, **\-t**\=_seconds_[¶](#time-t-seconds "Link to this heading")

Seconds to wait before forcibly stopping running containers within the pod. Use -1 for infinite wait.

The --force option must be specified to use the --time option.

# EXAMPLE[¶](#example "Link to this heading")

Remove pod with a given name:

podman pod rm mywebserverpod

Remove multiple pods with given names and/or IDs:

podman pod rm mywebserverpod myflaskserverpod 860a4b23

Forcefully remove pod with a given ID:

podman pod rm -f 860a4b23

Forcefully remove all pods:

podman pod rm -f -a
podman pod rm -fa

Remove pod using ID specified in a given file:

podman pod rm --pod-id-file /path/to/id/file

# Exit Status[¶](#exit-status "Link to this heading")

**0** All specified pods removed

**1** One of the specified pods did not exist, and no other failures

**2** One of the specified pods is attached to a container

**125** The command fails for any other reason

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-rm.1.md.txt)
