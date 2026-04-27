<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-prune.1.html
retrieved: 2026-04-26T20:16:06.596841+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-prune.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-prune - Remove all stopped pods and their containers

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod prune** \[_options_\]

# DESCRIPTION[¶](#description "Link to this heading")

**podman pod prune** removes all stopped pods and their containers from local storage.

# OPTIONS[¶](#options "Link to this heading")

## **\--force**, **\-f**[¶](#force-f "Link to this heading")

Force removal of all running pods and their containers. The default is false.

# EXAMPLES[¶](#examples "Link to this heading")

Remove all stopped pods and their containers from local storage.

$ sudo podman pod prune
WARNING! This will remove all stopped/exited pods..
Are you sure you want to continue? [y/N] y
22b8813332948064b6566370088c5e0230eeaf15a58b1c5646859fd9fc364fe7
2afb26869fe5beab979c234afb75c7506063cd4655b1a73557c9d583ff1aebe9
49161ad2a722cf18722f0e17199a9e840703a17d1158cdeda502b6d54080f674
5ca429f37fb83a9f54eea89e3a9102b7780a6e6ae5f132db0672da551d862c4a
6bb06573787efb8b0675bc88ebf8361f1a56d3ac7922d1a6436d8f59ffd955f1

Force removal of all running pods and their containers.

$ sudo podman pod prune --force
22b8813332948064b6566370088c5e0230eeaf15a58b1c5646859fd9fc364fe7
2afb26869fe5beab979c234afb75c7506063cd4655b1a73557c9d583ff1aebe9
49161ad2a722cf18722f0e17199a9e840703a17d1158cdeda502b6d54080f674
5ca429f37fb83a9f54eea89e3a9102b7780a6e6ae5f132db0672da551d862c4a

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**

# HISTORY[¶](#history "Link to this heading")

April 2019, Originally compiled by Peter Hunt (pehunt at redhat dot com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-prune.1.md.txt)
