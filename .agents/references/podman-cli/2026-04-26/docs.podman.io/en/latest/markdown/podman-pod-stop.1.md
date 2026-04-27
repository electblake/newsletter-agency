<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-stop.1.html
retrieved: 2026-04-26T20:16:07.643250+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-stop.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-stop - Stop one or more pods

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod stop** \[_options_\] _pod_ …

# DESCRIPTION[¶](#description "Link to this heading")

Stop containers in one or more pods. You may use pod IDs or names as input.

# OPTIONS[¶](#options "Link to this heading")

## **\--all**, **\-a**[¶](#all-a "Link to this heading")

Stops all pods

## **\--ignore**, **\-i**[¶](#ignore-i "Link to this heading")

Ignore errors when specified pods are not in the container store. A user might have decided to manually remove a pod which leads to a failure during the ExecStop directive of a systemd service referencing that pod.

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--pod-id-file**\=_file_[¶](#pod-id-file-file "Link to this heading")

Read pod ID from the specified _file_ and stop the pod. Can be specified multiple times.

## **\--time**, **\-t**\=_seconds_[¶](#time-t-seconds "Link to this heading")

Seconds to wait before forcibly stopping running containers within the pod. Use -1 for infinite wait.

# EXAMPLE[¶](#example "Link to this heading")

Stop pod with a given name.

$ podman pod stop mywebserverpod
cc8f0bea67b1a1a11aec1ecd38102a1be4b145577f21fc843c7c83b77fc28907

Stop multiple pods with given IDs.

$ podman pod stop 490eb 3557fb
490eb241aaf704d4dd2629904410fe4aa31965d9310a735f8755267f4ded1de5
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab

Stop the last created pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

$ podman pod stop --latest
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab

Stop all pods.

$ podman pod stop --all
19456b4cd557eaf9629825113a552681a6013f8c8cad258e36ab825ef536e818
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab
490eb241aaf704d4dd2629904410fe4aa31965d9310a735f8755267f4ded1de5
70c358daecf71ef9be8f62404f926080ca0133277ef7ce4f6aa2d5af6bb2d3e9
cc8f0bea67b1a1a11aec1ecd38102a1be4b145577f21fc843c7c83b77fc28907

Stop two pods via --pod-id-file.

$ podman pod stop --pod-id-file file1 --pod-id-file file2
19456b4cd557eaf9629825113a552681a6013f8c8cad258e36ab825ef536e818
cc8f0bea67b1a1a11aec1ecd38102a1be4b145577f21fc843c7c83b77fc28907

Stop all pods with a timeout of 1 second.

$ podman pod stop -a -t 1
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab
490eb241aaf704d4dd2629904410fe4aa31965d9310a735f8755267f4ded1de5
70c358daecf71ef9be8f62404f926080ca0133277ef7ce4f6aa2d5af6bb2d3e9

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **[podman-pod-start(1)](https://docs.podman.io/en/latest/markdown/podman-pod-start.1.html)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-stop.1.md.txt)
