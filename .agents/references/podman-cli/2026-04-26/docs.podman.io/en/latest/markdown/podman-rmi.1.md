<!--
source: https://docs.podman.io/en/latest/markdown/podman-rmi.1.html
retrieved: 2026-04-26T20:16:13.662371+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-rmi.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-rmi - Remove one or more locally stored images

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman rmi** \[_options_\] _image_ \[…\]

**podman image rm** \[_options_\] _image_ \[…\]

# DESCRIPTION[¶](#description "Link to this heading")

Removes one or more locally stored images. Passing an argument _image_ deletes it, along with any of its dangling parent images. A dangling image is an image without a tag and without being referenced by another image.

Note: To delete an image from a remote registry, use the [**skopeo delete**](https://github.com/containers/skopeo/blob/main/docs/skopeo-delete.1.md) command. Some registries do not allow users to delete an image via a CLI remotely.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Remove all images in the local storage.

## **\--force**, **\-f**[¶](#force-f "Link to this heading")

This option causes Podman to remove all containers that are using the image before removing the image from the system.

## **\--ignore**, **\-i**[¶](#ignore-i "Link to this heading")

If a specified image does not exist in the local storage, ignore it and do not throw an error.

## **\--no-prune**[¶](#no-prune "Link to this heading")

This option does not remove dangling parents of the specified image.

# EXAMPLES[¶](#examples "Link to this heading")

Remove an image by its short ID

$ podman rmi c0ed59d05ff7

Remove an image and its associated containers.

$ podman rmi --force imageID

Remove multiple images by their shortened IDs.

$ podman rmi c4dfb1609ee2 93fd78260bd1 c0ed59d05ff7

Remove all images and containers.

$ podman rmi -a -f

Remove an absent image with and without the `--ignore` flag.

$ podman rmi --ignore nothing
$ podman rmi nothing
Error: nothing: image not known

Remove an image but keep any parents of it.

podman rmi --no-prune d29200bf974d
Deleted: d29200bf974dbc48dc66c23c4031548531b6b5943e5f25ee7bda232e3b6b27f4

# Exit Status[¶](#exit-status "Link to this heading")

**0** All specified images removed

**1** One of the specified images did not exist, and no other failures

**2** One of the specified images has child images or is being used by a container

**125** The command fails for any other reason

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[skopeo-delete(1)](https://github.com/containers/skopeo/blob/main/docs/skopeo-delete.1.md)**

# HISTORY[¶](#history "Link to this heading")

March 2017, Originally compiled by Dan Walsh [dwalsh@redhat.com](mailto:dwalsh%40redhat.com)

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-rmi.1.md.txt)
