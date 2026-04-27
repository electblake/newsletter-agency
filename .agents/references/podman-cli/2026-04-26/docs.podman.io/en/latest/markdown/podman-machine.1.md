<!--
source: https://docs.podman.io/en/latest/markdown/podman-machine.1.html
retrieved: 2026-04-26T20:16:15.303061+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-machine.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-machine - Manage Podman’s virtual machine

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman machine** _subcommand_

# DESCRIPTION[¶](#description "Link to this heading")

`podman machine` is a set of subcommands that manage Podman’s virtual machine.

Podman on MacOS and Windows requires a virtual machine. This is because containers are Linux - containers do not run on any other OS because containers’ core functionality are tied to the Linux kernel. Podman machine must be used to manage MacOS and Windows machines, but can be optionally used on Linux.

All `podman machine` commands are rootless only.

NOTE: The podman-machine configuration file is managed under the`$XDG_CONFIG_HOME/containers/podman/machine/` directory. Changing the `$XDG_CONFIG_HOME`environment variable while the machines are running can lead to unexpected behavior.

Podman machine behaviour can be modified via the \[machine\] section in the containers.conf(5) file.

Podman is based on virtual machine providers. The following table describes which providers are supported by platform. The asterisk denotes the default provider for the platform.

| Platform | Provider  |
| -------- | --------- |
| Linux    | qemu\*    |
| MacOS    | libkrun\* |
| MacOS    | applehv   |
| Windows  | wsl\*     |
| Windows  | hyperv    |

# SUBCOMMANDS[¶](#subcommands "Link to this heading")

| Command | Man Page                                                                                             | Description                                                     |
| ------- | ---------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| cp      | [podman-machine-cp(1)](https://docs.podman.io/en/latest/markdown/podman-machine-cp.1.html)           | Securely copy contents between the host and the virtual machine |
| info    | [podman-machine-info(1)](https://docs.podman.io/en/latest/markdown/podman-machine-info.1.html)       | Display machine host info                                       |
| init    | [podman-machine-init(1)](https://docs.podman.io/en/latest/markdown/podman-machine-init.1.html)       | Initialize a new virtual machine                                |
| inspect | [podman-machine-inspect(1)](https://docs.podman.io/en/latest/markdown/podman-machine-inspect.1.html) | Inspect one or more virtual machines                            |
| list    | [podman-machine-list(1)](https://docs.podman.io/en/latest/markdown/podman-machine-list.1.html)       | List virtual machines                                           |
| os      | [podman-machine-os(1)](https://docs.podman.io/en/latest/markdown/podman-machine-os.1.html)           | Manage a Podman virtual machine’s OS                            |
| reset   | [podman-machine-reset(1)](https://docs.podman.io/en/latest/markdown/podman-machine-reset.1.html)     | Reset Podman machines and environment                           |
| rm      | [podman-machine-rm(1)](https://docs.podman.io/en/latest/markdown/podman-machine-rm.1.html)           | Remove a virtual machine                                        |
| set     | [podman-machine-set(1)](https://docs.podman.io/en/latest/markdown/podman-machine-set.1.html)         | Set a virtual machine setting                                   |
| ssh     | [podman-machine-ssh(1)](https://docs.podman.io/en/latest/markdown/podman-machine-ssh.1.html)         | SSH into a virtual machine                                      |
| start   | [podman-machine-start(1)](https://docs.podman.io/en/latest/markdown/podman-machine-start.1.html)     | Start a virtual machine                                         |
| stop    | [podman-machine-stop(1)](https://docs.podman.io/en/latest/markdown/podman-machine-stop.1.html)       | Stop a virtual machine                                          |

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-machine-cp(1)](https://docs.podman.io/en/latest/markdown/podman-machine-cp.1.html)**, **[podman-machine-info(1)](https://docs.podman.io/en/latest/markdown/podman-machine-info.1.html)**, **[podman-machine-init(1)](https://docs.podman.io/en/latest/markdown/podman-machine-init.1.html)**, **[podman-machine-list(1)](https://docs.podman.io/en/latest/markdown/podman-machine-list.1.html)**, **[podman-machine-os(1)](https://docs.podman.io/en/latest/markdown/podman-machine-os.1.html)**, **[podman-machine-rm(1)](https://docs.podman.io/en/latest/markdown/podman-machine-rm.1.html)**, **[podman-machine-ssh(1)](https://docs.podman.io/en/latest/markdown/podman-machine-ssh.1.html)**, **[podman-machine-start(1)](https://docs.podman.io/en/latest/markdown/podman-machine-start.1.html)**, **[podman-machine-stop(1)](https://docs.podman.io/en/latest/markdown/podman-machine-stop.1.html)**, **[podman-machine-inspect(1)](https://docs.podman.io/en/latest/markdown/podman-machine-inspect.1.html)**, **[podman-machine-reset(1)](https://docs.podman.io/en/latest/markdown/podman-machine-reset.1.html)**, **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)**

## Troubleshooting[¶](#troubleshooting "Link to this heading")

See [podman-troubleshooting(7)](https://github.com/containers/podman/blob/main/troubleshooting.md)for solutions to common issues.

# HISTORY[¶](#history "Link to this heading")

March 2021, Originally compiled by Ashley Cui [acui@redhat.com](mailto:acui%40redhat.com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-machine.1.md.txt)
