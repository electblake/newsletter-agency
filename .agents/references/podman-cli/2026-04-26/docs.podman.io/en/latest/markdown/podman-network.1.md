<!--
source: https://docs.podman.io/en/latest/markdown/podman-network.1.html
retrieved: 2026-04-26T20:16:13.802554+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-network.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-network - Manage Podman networks

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman network** _subcommand_

# DESCRIPTION[¶](#description "Link to this heading")

The network command manages networks for Podman.

Podman uses [Netavark](https://github.com/containers/netavark) as the network backend.

# COMMANDS[¶](#commands "Link to this heading")

| Command    | Man Page                                                                                                   | Description                                                |
| ---------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| connect    | [podman-network-connect(1)](https://docs.podman.io/en/latest/markdown/podman-network-connect.1.html)       | Connect a container to a network                           |
| create     | [podman-network-create(1)](https://docs.podman.io/en/latest/markdown/podman-network-create.1.html)         | Create a Podman network                                    |
| disconnect | [podman-network-disconnect(1)](https://docs.podman.io/en/latest/markdown/podman-network-disconnect.1.html) | Disconnect a container from a network                      |
| exists     | [podman-network-exists(1)](https://docs.podman.io/en/latest/markdown/podman-network-exists.1.html)         | Check if the given network exists                          |
| inspect    | [podman-network-inspect(1)](https://docs.podman.io/en/latest/markdown/podman-network-inspect.1.html)       | Display the network configuration for one or more networks |
| ls         | [podman-network-ls(1)](https://docs.podman.io/en/latest/markdown/podman-network-ls.1.html)                 | Display a summary of networks                              |
| prune      | [podman-network-prune(1)](https://docs.podman.io/en/latest/markdown/podman-network-prune.1.html)           | Remove all unused networks                                 |
| reload     | [podman-network-reload(1)](https://docs.podman.io/en/latest/markdown/podman-network-reload.1.html)         | Reload network configuration for containers                |
| rm         | [podman-network-rm(1)](https://docs.podman.io/en/latest/markdown/podman-network-rm.1.html)                 | Remove one or more networks                                |
| update     | [podman-network-update(1)](https://docs.podman.io/en/latest/markdown/podman-network-update.1.html)         | Update an existing Podman network                          |

# SUBNET NOTES[¶](#subnet-notes "Link to this heading")

Podman requires specific default IPs and, thus, network subnets. The default values used by Podman can be modified in the **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)** file.

## Podman network[¶](#podman-network "Link to this heading")

The default bridge network (called `podman`) uses 10.88.0.0/16 as a subnet. When Podman runs as root, the `podman` network is used as default. It is the same as adding the option `--network bridge` or `--network podman`. This subnet can be changed in **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)** under the \[network\] section. Set the `default_subnet` to any subnet that is free in the environment. The name of the default network can also be changed from `podman` to another name using the default network key. Note that this is only done when no containers are running.

## Pasta[¶](#pasta "Link to this heading")

Pasta by default performs no Network Address Translation (NAT) and copies the IPs from your main interface into the container namespace. If pasta cannot find an interface with the default route, it will select an interface if there is only one interface with a valid route. If you do not have a default route and several interfaces have defined routes, pasta will be unable to figure out the correct interface and it will fail to start. To specify the interface, use `-i` option to pasta. A default set of pasta options can be set in **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)** under the `[network]` section with the `pasta_options` key.

Pasta is the default rootless networking tool.

## Podman network create[¶](#podman-network-create "Link to this heading")

When a new network is created with a `podman network create` command, and no subnet is given with the --subnet option, Podman starts picking a free subnet from 10.89.0.0/24 to 10.255.255.0/24\. Use the `default_subnet_pools` option under the `[network]` section in **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)** to change the range and/or size that is assigned by default.

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-network-create(1)](https://docs.podman.io/en/latest/markdown/podman-network-create.1.html)**, **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-network.1.md.txt)
