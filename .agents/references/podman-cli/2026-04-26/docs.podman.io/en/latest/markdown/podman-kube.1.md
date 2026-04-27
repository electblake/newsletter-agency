<!--
source: https://docs.podman.io/en/latest/markdown/podman-kube.1.html
retrieved: 2026-04-26T20:16:14.103761+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-kube.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-kube - Play containers, pods or volumes based on a structured input file

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman kube** _subcommand_

# DESCRIPTION[¶](#description "Link to this heading")

The kube command recreates containers, pods or volumes based on the input from a structured (like YAML) file input. Containers are automatically started.

Note: The kube commands in podman focus on simplifying the process of moving containers from podman to a Kubernetes environment and from a Kubernetes environment back to podman. Podman is not replicating the kubectl CLI. Once containers are deployed to a Kubernetes cluster from podman, please use `kubectl` to manage the workloads in the cluster.

# COMMANDS[¶](#commands "Link to this heading")

| Command  | Man Page                                                                                         | Description                                                                         |
| -------- | ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| apply    | [podman-kube-apply(1)](https://docs.podman.io/en/latest/markdown/podman-kube-apply.1.html)       | Apply Kubernetes YAML based on containers, pods, or volumes to a Kubernetes cluster |
| down     | [podman-kube-down(1)](https://docs.podman.io/en/latest/markdown/podman-kube-down.1.html)         | Remove containers and pods based on Kubernetes YAML.                                |
| generate | [podman-kube-generate(1)](https://docs.podman.io/en/latest/markdown/podman-kube-generate.1.html) | Generate Kubernetes YAML based on containers, pods or volumes.                      |
| play     | [podman-kube-play(1)](https://docs.podman.io/en/latest/markdown/podman-kube-play.1.html)         | Create containers, pods and volumes based on Kubernetes YAML.                       |

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **[podman-container(1)](https://docs.podman.io/en/latest/markdown/podman-container.1.html)**, **[podman-kube-play(1)](https://docs.podman.io/en/latest/markdown/podman-kube-play.1.html)**, **[podman-kube-down(1)](https://docs.podman.io/en/latest/markdown/podman-kube-down.1.html)**, **[podman-kube-generate(1)](https://docs.podman.io/en/latest/markdown/podman-kube-generate.1.html)**, **[podman-kube-apply(1)](https://docs.podman.io/en/latest/markdown/podman-kube-apply.1.html)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-kube.1.md.txt)
