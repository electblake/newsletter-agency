<!--
source: https://docs.podman.io/en/latest/markdown/podman-pod-logs.1.html
retrieved: 2026-04-26T20:16:06.053932+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-pod-logs.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-pod-logs - Display logs for pod with one or more containers

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman pod logs** \[_options_\] _pod_

# DESCRIPTION[¶](#description "Link to this heading")

The podman pod logs command batch-retrieves whatever logs are present with all the containers of a pod. Pod logs can be filtered by container name or ID using flag **\-c** or **\--container** if needed.

Note: A long-running `podman pod log` command with a `-f` or `--follow` option needs to be reinvoked if a new container is added to the pod dynamically; otherwise, logs of newly added containers are not visible in the log stream.

# OPTIONS[¶](#options "Link to this heading")

## **\--color**[¶](#color "Link to this heading")

Output the containers with different colors in the log.

## **\--container**, **\-c**[¶](#container-c "Link to this heading")

By default, `podman pod logs` retrieves logs for all the containers available within the pod, differentiated by the field `container`. However, there are use cases where the user wants to limit the log stream only to a particular container of a pod. For such cases, `-c` can be used like `podman pod logs -c ctrNameorID podname`.

## **\--follow**, **\-f**[¶](#follow-f "Link to this heading")

Follow log output. Default is false.

Note: When following a pod which is removed by `podman pod rm`or removed on exit (`podman run --rm ...`), there is a chance that the log file is removed before `podman pod logs` reads the final content.

## **\--latest**, **\-l**[¶](#latest-l "Link to this heading")

Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--names**, **\-n**[¶](#names-n "Link to this heading")

Output the container names instead of the container IDs in the log.

## **\--since**\=_TIMESTAMP_[¶](#since-timestamp "Link to this heading")

Show logs since TIMESTAMP. The --since option can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the client machine’s time. Supported formats for date formatted time stamps include RFC3339Nano, RFC3339, 2006-01-02T15:04:05, 2006-01-02T15:04:05.999999999, 2006-01-02Z07:00, and 2006-01-02.

## **\--tail**\=_LINES_[¶](#tail-lines "Link to this heading")

Output the specified number of LINES at the end of the logs. LINES must be an integer. Defaults to -1, which prints all lines

## **\--timestamps**, **\-t**[¶](#timestamps-t "Link to this heading")

Show timestamps in the log outputs. The default is false

## **\--until**\=_TIMESTAMP_[¶](#until-timestamp "Link to this heading")

Show logs until TIMESTAMP. The --until option can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the client machine’s time. Supported formats for date formatted time stamps include RFC3339Nano, RFC3339, 2006-01-02T15:04:05, 2006-01-02T15:04:05.999999999, 2006-01-02Z07:00, and 2006-01-02.

# EXAMPLE[¶](#example "Link to this heading")

To view a pod’s logs:

podman pod logs -t podIdorName

To view logs of a specific container on the pod:

podman pod logs -c ctrIdOrName podIdOrName

To view all pod logs:

podman pod logs -t --since 0 myserver-pod-1

To view a pod’s logs since a certain time:

podman pod logs -t --since 2017-08-07T10:10:09.055837383-04:00 myserver-pod-1

To view a pod’s logs generated in the last 10 minutes:

podman pod logs --since 10m myserver-pod-1

To view a pod’s logs until 30 minutes ago:

podman pod logs --until 30m myserver-pod-1

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[podman-pod(1)](https://docs.podman.io/en/latest/markdown/podman-pod.1.html)**, **[podman-pod-rm(1)](https://docs.podman.io/en/latest/markdown/podman-pod-rm.1.html)**, **[podman-logs(1)](https://docs.podman.io/en/latest/markdown/podman-logs.1.html)**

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-pod-logs.1.md.txt)
