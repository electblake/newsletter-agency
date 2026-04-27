<!--
source: https://docs.podman.io/en/latest/markdown/podman-compose.1.html
retrieved: 2026-04-26T20:16:15.854121+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-compose.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-compose - Run Compose workloads via an external compose provider

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman compose** \[_options_\] \[_command_ \[_arg_ …\]\]

# DESCRIPTION[¶](#description "Link to this heading")

**podman compose** is a thin wrapper around an external compose provider such as docker-compose or podman-compose. This means that `podman compose` is executing another tool that implements the compose functionality but sets up the environment in a way to let the compose provider communicate transparently with the local Podman socket. The specified options as well as the command and argument are passed directly to the compose provider.

The default compose providers are `docker-compose` and `podman-compose`. If installed, `docker-compose` takes precedence since it is the original implementation of the Compose specification and is widely used on the supported platforms (i.e., Linux, Mac OS, Windows).

If you want to change the default behavior or have a custom installation path for your provider of choice, please change the `compose_providers` field in `containers.conf(5)` to `compose_providers = ["/path/to/provider"]`. You may also set the `PODMAN_COMPOSE_PROVIDER` environment variable.

By default, `podman compose` will emit a warning saying that it executes an external command. This warning can be disabled by setting `compose_warning_logs` to false in `containers.conf(5)` or setting the `PODMAN_COMPOSE_WARNING_LOGS` environment variable to false. See the man page for `containers.conf(5)` for more information.

# OPTIONS[¶](#options "Link to this heading")

To see supported options of the installed compose provider, please run `podman compose --help`.

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[containers.conf(5)](https://github.com/containers/container-libs/blob/main/common/docs/containers.conf.5.md)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-compose.1.md.txt)
