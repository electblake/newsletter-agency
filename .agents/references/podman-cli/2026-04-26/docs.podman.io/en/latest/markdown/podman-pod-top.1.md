<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-top.1.html
retrieved: 2026-04-26T20:16:07.872954+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-top.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-top - Display the running processes of containers in a pod

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod top** \[_options_\] _pod_ \[_format-descriptors_\]

# DESCRIPTION[¶](#description "Link to this heading")

Display the running processes of containers in a pod. The _format-descriptors_ are ps (1) compatible AIX format descriptors but extended to print additional information, such as the seccomp mode or the effective capabilities of a given process. The descriptors can either be passed as separate arguments or as a single comma-separated argument.

# OPTIONS[¶](#options "Link to this heading")

## **\--help**, **\-h**[¶](#help-h "Link to this heading")

Print usage statement

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

# FORMAT DESCRIPTORS[¶](#format-descriptors "Link to this heading")

For a full list of available descriptors, see podman-top(1)

# EXAMPLES[¶](#examples "Link to this heading")

Print top data for the specified pod. By default, `podman-pod-top` prints data similar to `ps -ef`:

$ podman pod top b031293491cc
USER   PID   PPID   %CPU    ELAPSED             TTY   TIME   COMMAND
root   1     0      0.000   2h5m38.737137571s   ?     0s     top
root   8     0      0.000   2h5m15.737228361s   ?     0s     top

The output can be controlled by specifying format descriptors as arguments after the pod.

Print the pod top data fields pid,seccomp, args and %C on the latest pod created. (This -l option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

$ podman pod top -l pid seccomp args %C
PID   SECCOMP   COMMAND   %CPU
1     filter    top       0.000
1     filter    /bin/sh   0.000

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **ps(1)**, **seccomp(2)**, **proc(5)**, **capabilities(7)**

# HISTORY[¶](#history "Link to this heading")

August 2018, Originally compiled by Peter Hunt [pehunt@redhat.com](mailto:pehunt%40redhat.com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-top.1.md.txt)
