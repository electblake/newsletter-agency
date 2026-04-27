<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-exists.1.html
retrieved: 2026-04-26T20:16:05.543213+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-exists.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-exists - Check if a pod exists in local storage

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod exists** _pod_

# DESCRIPTION[¶](#description "Link to this heading")

**podman pod exists** checks if a pod exists in local storage. The **ID** or **Name**of the pod may be used as input. Podman returns an exit code of `0` when the pod is found. A `1` is returned otherwise. An exit code of `125` indicates there was an issue accessing the local storage.

# EXAMPLES[¶](#examples "Link to this heading")

Check if specified pod exists in local storage (the pod does actually exist):

$ sudo podman pod exists web; echo $?
0

Check if specified pod exists in local storage (the pod does not actually exist):

$ sudo podman pod exists backend; echo $?
1

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**

# HISTORY[¶](#history "Link to this heading")

December 2018, Originally compiled by Brent Baude (bbaude at redhat dot com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-exists.1.md.txt)
