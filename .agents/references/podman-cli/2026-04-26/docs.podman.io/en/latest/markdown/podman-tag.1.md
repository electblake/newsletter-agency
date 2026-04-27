<!--
source: https://docs.podman.io/en/latest/markdown/podman-tag.1.html
retrieved: 2026-04-26T20:16:13.550137+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-tag.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-tag - Add an additional name to a local image

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman tag** _image_\[:_tag_\] \[_target-name_\[:_tag_\]…\] \[_options_\]

**podman image tag** _image_\[:_tag_\] \[_target-name_\[:_tag_\]…\] \[_options_\]

# DESCRIPTION[¶](#description "Link to this heading")

Assigns a new image name to an existing image. A full name refers to the entire image name, including the optional _tag_ after the `:`. If there is no _tag_provided, then Podman defaults to `latest` for both the _image_ and the_target-name_.

# OPTIONS[¶](#options "Link to this heading")

## **\--help**, **\-h**[¶](#help-h "Link to this heading")

Print usage statement

# EXAMPLES[¶](#examples "Link to this heading")

Tag specified image with an image name defaulting to :latest.

$ podman tag 0e3bbc2 fedora:latest

Tag specified image with fully specified image name.

$ podman tag httpd myregistryhost:5000/fedora/httpd:v2

Tag specified image with multiple tags.

$ podman tag mymariadb mycontainerregistry.io/namespace/mariadb:10 mycontainerregistry.io/namespace/mariadb:10.11 mycontainerregistry.io/namespace/mariadb:10.11.12

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**

# HISTORY[¶](#history "Link to this heading")

December 2019, Update description to refer to ‘name’ instead of ‘alias’ by Sascha Grunert [sgrunert@suse.com](mailto:sgrunert%40suse.com)July 2017, Originally compiled by Ryan Cole [rycole@redhat.com](mailto:rycole%40redhat.com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-tag.1.md.txt)
