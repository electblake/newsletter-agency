<!--
source: https://docs.podman.io/en/latest/markdown/podman-build.1.html
retrieved: 2026-04-26T20:16:08.466128+00:00
final_url: https://docs.podman.io/en/latest/markdown/podman-build.1.html
content_type: text/markdown
-->

# NAME[¶](#name "Link to this heading")

podman-build - Build a container image using a Containerfile

# SYNOPSIS[¶](#synopsis "Link to this heading")

**podman build** \[_options_\] \[_context_\]

**podman image build** \[_options_\] \[_context_\]

# DESCRIPTION[¶](#description "Link to this heading")

**podman build** Builds an image using instructions from one or more Containerfiles or Dockerfiles and a specified build context directory. A Containerfile uses the same syntax as a Dockerfile internally. For this document, a file referred to as a Containerfile can be a file named either ‘Containerfile’ or ‘Dockerfile’ exclusively. Any file that has additional extension attached will not be recognized by `podman build .` unless a `-f` flag is used to specify the file.

The build context directory can be specified as the http(s) URL of an archive, git repository or Containerfile.

When invoked with `-f` and a path to a Containerfile, with no explicit CONTEXT directory, Podman uses the Containerfile’s parent directory as its build context.

Containerfiles ending with a “.in” suffix are preprocessed via CPP(1). This can be useful to decompose Containerfiles into several reusable parts that can be used via CPP’s **#include** directive. Containerfiles ending in .in are restricted to no comment lines unless they are CPP commands. Note, a Containerfile.in file can still be used by other tools when manually preprocessing them via `cpp -E`.

When the URL is an archive, the contents of the URL is downloaded to a temporary location and extracted before execution.

When the URL is a Containerfile, the Containerfile is downloaded to a temporary location.

When a Git repository is set as the URL, the repository is cloned locally and then set as the context. A URL is treated as a Git repository if it has a `git://` prefix or a `.git` suffix.

NOTE: `podman build` uses code sourced from the `Buildah` project to build container images. This `Buildah` code creates `Buildah` containers for the`RUN` options in container storage. In certain situations, when the`podman build` crashes or users kill the `podman build` process, these external containers can be left in container storage. Use the `podman ps --all --external`command to see these containers.

`podman buildx build` command is an alias of `podman build`. Not all `buildx build` features are available in Podman. The `buildx build` option is provided for scripting compatibility.

# OPTIONS[¶](#options "Link to this heading")

## **\--add-host**\=_hostname\[;hostname\[;…\]\]_:_ip_[¶](#add-host-hostname-hostname-ip "Link to this heading")

Add a custom host-to-IP mapping to the container’s `/etc/hosts` file.

The option takes one or multiple semicolon-separated hostnames to be mapped to a single IPv4 or IPv6 address, separated by a colon. It can also be used to overwrite the IP addresses of hostnames Podman adds to `/etc/hosts` by default (also see the **\--name** and **\--hostname** options). This option can be specified multiple times to add additional mappings to `/etc/hosts`. It conflicts with the **\--no-hosts** option and conflicts with _no\_hosts=true_ in`containers.conf`.

Instead of an IP address, the special flag _host-gateway_ can be given. This resolves to an IP address the container can use to connect to the host. The IP address chosen depends on your network setup, thus there’s no guarantee that Podman can determine the _host-gateway_ address automatically, which will then cause Podman to fail with an error message. You can overwrite this IP address using the _host\_containers\_internal\_ip_ option in _containers.conf_.

The _host-gateway_ address is also used by Podman to automatically add the`host.containers.internal` and `host.docker.internal` hostnames to `/etc/hosts`. You can prevent that by either giving the **\--no-hosts** option, or by setting_host\_containers\_internal\_ip=”none”_ in _containers.conf_. If no _host-gateway_address was configured manually and Podman fails to determine the IP address automatically, Podman will silently skip adding these internal hostnames to`/etc/hosts`. If Podman is running in a virtual machine using `podman machine`(this includes Mac and Windows hosts), Podman will silently skip adding the internal hostnames to `/etc/hosts`, unless an IP address was configured manually; the internal hostnames are resolved by the gvproxy DNS resolver instead.

Podman will use the `/etc/hosts` file of the host as a basis by default, i.e. any hostname present in this file will also be present in the `/etc/hosts` file of the container. A different base file can be configured using the_base\_hosts\_file_ config in `containers.conf`.

## **\--all-platforms**[¶](#all-platforms "Link to this heading")

Instead of building for a set of platforms specified using the **\--platform** option, inspect the build’s base images, and build for all of the platforms for which they are all available. Stages that use _scratch_ as a starting point can not be inspected, so at least one non-_scratch_ stage must be present for detection to work usefully.

## **\--annotation**\=_annotation=value_[¶](#annotation-annotation-value "Link to this heading")

Add an image _annotation_ (e.g. annotation=_value_) to the image metadata. Can be used multiple times.

Note: this information is not present in Docker image formats, so it is discarded when writing images in Docker formats.

## **\--arch**\=_arch_[¶](#arch-arch "Link to this heading")

Set the architecture of the image to be built, and that of the base image to be pulled, if the build uses one, to the provided value instead of using the architecture of the build host. Unless overridden, subsequent lookups of the same image in the local storage matches this architecture, regardless of the host. (Examples: arm, arm64, 386, amd64, ppc64le, s390x)

## **\--authfile**\=_path_[¶](#authfile-path "Link to this heading")

Path of the authentication file. Default is `${XDG_RUNTIME_DIR}/containers/auth.json` on Linux, and `$HOME/.config/containers/auth.json` on Windows/macOS. The file is created by **[podman login](https://docs.podman.io/en/latest/markdown/podman-login.1.html)**. If the authorization state is not found there, `$HOME/.docker/config.json` is checked, which is set using **docker login**.

Note: There is also the option to override the default path of the authentication file by setting the `REGISTRY_AUTH_FILE` environment variable. This can be done with **export REGISTRY\_AUTH\_FILE=_path_**.

## **\--build-arg**\=_arg=value_[¶](#build-arg-arg-value "Link to this heading")

Specifies a build argument and its value, which is interpolated in instructions read from the Containerfiles in the same way that environment variables are, but which are not added to environment variable list in the resulting image’s configuration.

## **\--build-arg-file**\=_path_[¶](#build-arg-file-path "Link to this heading")

Specifies a file containing lines of build arguments of the form `arg=value`. The suggested file name is `argfile.conf`.

Comment lines beginning with `#` are ignored, along with blank lines. All others must be of the `arg=value` format passed to `--build-arg`.

If several arguments are provided via the `--build-arg-file`and `--build-arg` options, the build arguments are merged across all of the provided files and command line arguments.

Any file provided in a `--build-arg-file` option is read before the arguments supplied via the `--build-arg` option.

When a given argument name is specified several times, the last instance is the one that is passed to the resulting builds. This means `--build-arg`values always override those in a `--build-arg-file`.

## **\--build-context**\=_name=value_[¶](#build-context-name-value "Link to this heading")

Specify an additional build context using its short name and its location. Additional build contexts can be referenced in the same manner as we access different stages in COPY instruction.

Valid values are:

* Local directory – e.g. --build-context project2=../path/to/project2/src
* HTTP URL to a tarball – e.g. --build-context src=https://example.org/releases/src.tar
* Container image – specified with a container-image:// prefix, e.g. --build-context alpine=container-image://alpine:3.15, (also accepts docker://, docker-image://)

On the Containerfile side, reference the build context on all commands that accept the “from” parameter. Here’s how that might look:

FROM [name]
COPY --from=[name] ...
RUN --mount=from=[name] …

The value of \[name\] is matched with the following priority order:

* Named build context defined with --build-context \[name\]=..
* Stage defined with AS \[name\] inside Containerfile
* Image \[name\], either local or in a remote registry

## **\--cache-from**\=_image_[¶](#cache-from-image "Link to this heading")

Repository to utilize as a potential cache source. When specified, Buildah tries to look for cache images in the specified repository and attempts to pull cache images instead of actually executing the build steps locally. Buildah only attempts to pull previously cached images if they are considered as valid cache hits.

Use the `--cache-to` option to populate a remote repository with cache content.

Example

# populate a cache and also consult it
buildah build -t test --layers --cache-to registry/myrepo/cache --cache-from registry/myrepo/cache .

Note: `--cache-from` option is ignored unless `--layers` is specified.

## **\--cache-to**\=_image_[¶](#cache-to-image "Link to this heading")

Set this flag to specify a remote repository that is used to store cache images. Buildah attempts to push newly built cache image to the remote repository.

Note: Use the `--cache-from` option in order to use cache content in a remote repository.

Example

# populate a cache and also consult it
buildah build -t test --layers --cache-to registry/myrepo/cache --cache-from registry/myrepo/cache .

Note: `--cache-to` option is ignored unless `--layers` is specified.

## **\--cache-ttl**[¶](#cache-ttl "Link to this heading")

Limit the use of cached images to only consider images with created timestamps less than _duration_ ago. For example if `--cache-ttl=1h` is specified, Buildah considers intermediate cache images which are created under the duration of one hour, and intermediate cache images outside this duration is ignored.

Note: Setting `--cache-ttl=0` manually is equivalent to using `--no-cache` in the implementation since this means that the user does not want to use cache at all.

## **\--cap-add**\=_CAP\_xxx_[¶](#cap-add-cap-xxx "Link to this heading")

When executing RUN instructions, run the command specified in the instruction with the specified capability added to its capability set. Certain capabilities are granted by default; this option can be used to add more.

## **\--cap-drop**\=_CAP\_xxx_[¶](#cap-drop-cap-xxx "Link to this heading")

When executing RUN instructions, run the command specified in the instruction with the specified capability removed from its capability set. The CAP\_CHOWN, CAP\_DAC\_OVERRIDE, CAP\_FOWNER, CAP\_FSETID, CAP\_KILL, CAP\_NET\_BIND\_SERVICE, CAP\_SETFCAP, CAP\_SETGID, CAP\_SETPCAP, and CAP\_SETUID capabilities are granted by default; this option can be used to remove them.

If a capability is specified to both the **\--cap-add** and **\--cap-drop**options, it is dropped, regardless of the order in which the options were given.

## **\--cert-dir**\=_path_[¶](#cert-dir-path "Link to this heading")

Use certificates at _path_ (\*.crt, \*.cert, \*.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see **[containers-certs.d(5)](https://github.com/containers/image/blob/main/docs/containers-certs.d.5.md)**. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--cgroup-parent**\=_path_[¶](#cgroup-parent-path "Link to this heading")

Path to cgroups under which the cgroup for the container is created. If the path is not absolute, the path is considered to be relative to the cgroups path of the init process. Cgroups are created if they do not already exist.

## **\--cgroupns**\=_how_[¶](#cgroupns-how "Link to this heading")

Sets the configuration for cgroup namespaces when handling `RUN` instructions. The configured value can be “” (the empty string) or “private” to indicate that a new cgroup namespace is created, or it can be “host” to indicate that the cgroup namespace in which `buildah` itself is being run is reused.

## **\--compat-volumes**[¶](#compat-volumes "Link to this heading")

Handle directories marked using the VOLUME instruction (both in this build, and those inherited from base images) such that their contents can only be modified by ADD and COPY instructions. Any changes made in those locations by RUN instructions will be reverted. Before the introduction of this option, this behavior was the default, but it is now disabled by default.

## **\--compress**[¶](#compress "Link to this heading")

This option is added to be aligned with other containers CLIs. Podman doesn’t communicate with a daemon or a remote server. Thus, compressing the data before sending it is irrelevant to Podman. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

## **\--cpp-flag**\=_flags_[¶](#cpp-flag-flags "Link to this heading")

Set additional flags to pass to the C Preprocessor cpp(1). Containerfiles ending with a “.in” suffix is preprocessed via cpp(1). This option can be used to pass additional flags to cpp.Note: You can also set default CPPFLAGS by setting the BUILDAH\_CPPFLAGS environment variable (e.g., export BUILDAH\_CPPFLAGS=”-DDEBUG”).

## **\--cpu-period**\=_limit_[¶](#cpu-period-limit "Link to this heading")

Set the CPU period for the Completely Fair Scheduler (CFS), which is a duration in microseconds. Once the container’s CPU quota is used up, it will not be scheduled to run until the current period ends. Defaults to 100000 microseconds.

On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error

This option is not supported on cgroups V1 rootless systems.

## **\--cpu-quota**\=_limit_[¶](#cpu-quota-limit "Link to this heading")

Limit the CPU Completely Fair Scheduler (CFS) quota.

Limit the container’s CPU usage. By default, containers run with the full CPU resource. The limit is a number in microseconds. If a number is provided, the container is allowed to use that much CPU time until the CPU period ends (controllable via **\--cpu-period**).

On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error

This option is not supported on cgroups V1 rootless systems.

## **\--cpu-shares**, **\-c**\=_shares_[¶](#cpu-shares-c-shares "Link to this heading")

CPU shares (relative weight).

By default, all containers get the same proportion of CPU cycles. This proportion can be modified by changing the container’s CPU share weighting relative to the combined weight of all the running containers. Default weight is **1024**.

The proportion only applies when CPU-intensive processes are running. When tasks in one container are idle, other containers can use the left-over CPU time. The actual amount of CPU time varies depending on the number of containers running on the system.

For example, consider three containers, one has a cpu-share of 1024 and two others have a cpu-share setting of 512\. When processes in all three containers attempt to use 100% of CPU, the first container receives 50% of the total CPU time. If a fourth container is added with a cpu-share of 1024, the first container only gets 33% of the CPU. The remaining containers receive 16.5%, 16.5% and 33% of the CPU.

On a multi-core system, the shares of CPU time are distributed over all CPU cores. Even if a container is limited to less than 100% of CPU time, it can use 100% of each individual CPU core.

For example, consider a system with more than three cores. If the container _C0_ is started with **\--cpu-shares=512** running one process, and another container _C1_ with **\--cpu-shares=1024** running two processes, this can result in the following division of CPU shares:

| PID | container | CPU | CPU share    |
| --- | --------- | --- | ------------ |
| 100 | C0        | 0   | 100% of CPU0 |
| 101 | C1        | 1   | 100% of CPU1 |
| 102 | C1        | 2   | 100% of CPU2 |

On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error

This option is not supported on cgroups V1 rootless systems.

## **\--cpuset-cpus**\=_number_[¶](#cpuset-cpus-number "Link to this heading")

CPUs in which to allow execution. Can be specified as a comma-separated list (e.g. **0,1**), as a range (e.g. **0-3**), or any combination thereof (e.g. **0-3,7,11-15**).

On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error

This option is not supported on cgroups V1 rootless systems.

## **\--cpuset-mems**\=_nodes_[¶](#cpuset-mems-nodes "Link to this heading")

Memory nodes (MEMs) in which to allow execution (0-3, 0,1). Only effective on NUMA systems.

If there are four memory nodes on the system (0-3), use **\--cpuset-mems=0,1**then processes in the container only uses memory from the first two memory nodes.

On some systems, changing the resource limits may not be allowed for non-root users. For more details, see https://github.com/containers/podman/blob/main/troubleshooting.md#26-running-containers-with-resource-limits-fails-with-a-permissions-error

This option is not supported on cgroups V1 rootless systems.

## **\--created-annotation**[¶](#created-annotation "Link to this heading")

Add an image _annotation_ (see also **\--annotation**) to the image metadata setting “org.opencontainers.image.created” to the current time, or to the datestamp specified to the **\--source-date-epoch** or **\--timestamp** flag, if either was used. If _false_, no such annotation will be present in the written image.

Note: this information is not present in Docker image formats, so it is discarded when writing images in Docker formats.

## **\--creds**\=_\[username\[:password\]\]_[¶](#creds-username-password "Link to this heading")

The \[username\[:password\]\] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.

Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see `containers-registries.conf(5)`); to authenticate against those consider using a `containers-auth.json(5)` file.

## **\--cw**\=_options_[¶](#cw-options "Link to this heading")

Produce an image suitable for use as a confidential workload running in a trusted execution environment (TEE) using krun (i.e., _crun_ built with the libkrun feature enabled and invoked as _krun_). Instead of the conventional contents, the root filesystem of the image will contain an encrypted disk image and configuration information for krun.

The value for _options_ is a comma-separated list of key=value pairs, supplying configuration information which is needed for producing the additional data which will be included in the container image.

Recognized _keys_ are:

_attestation\_url_: The location of a key broker / attestation server. If a value is specified, the new image’s workload ID, along with the passphrase used to encrypt the disk image, will be registered with the server, and the server’s location will be stored in the container image. At run-time, krun is expected to contact the server to retrieve the passphrase using the workload ID, which is also stored in the container image. If no value is specified, a _passphrase_ value _must_ be specified.

_cpus_: The number of virtual CPUs which the image expects to be run with at run-time. If not specified, a default value will be supplied.

_firmware\_library_: The location of the libkrunfw-sev shared library. If not specified, `buildah` checks for its presence in a number of hard-coded locations.

_memory_: The amount of memory which the image expects to be run with at run-time, as a number of megabytes. If not specified, a default value will be supplied.

_passphrase_: The passphrase to use to encrypt the disk image which will be included in the container image. If no value is specified, but an _attestation\_url_ value is specified, a randomly-generated passphrase will be used. The authors recommend setting an _attestation\_url_ but not a _passphrase_.

_slop_: Extra space to allocate for the disk image compared to the size of the container image’s contents, expressed either as a percentage (..%) or a size value (bytes, or larger units if suffixes like KB or MB are present), or a sum of two or more such specifications. If not specified, `buildah` guesses that 25% more space than the contents will be enough, but this option is provided in case its guess is wrong.

_type_: The type of trusted execution environment (TEE) which the image should be marked for use with. Accepted values are “SEV” (AMD Secure Encrypted Virtualization - Encrypted State) and “SNP” (AMD Secure Encrypted Virtualization - Secure Nested Paging). If not specified, defaults to “SNP”.

_workload\_id_: A workload identifier which will be recorded in the container image, to be used at run-time for retrieving the passphrase which was used to encrypt the disk image. If not specified, a semi-random value will be derived from the base image’s image ID.

This option is not supported on the remote client, including Mac and Windows (excluding WSL2) machines.

## **\--decryption-key**\=_key\[:passphrase\]_[¶](#decryption-key-key-passphrase "Link to this heading")

The \[key\[:passphrase\]\] to be used for decryption of images. Key can point to keys and/or certificates. Decryption is tried with all keys. If the key is protected by a passphrase, it is required to be passed in the argument and omitted otherwise.

## **\--device**\=_host-device\[:container-device\]\[:permissions\]_[¶](#device-host-device-container-device-permissions "Link to this heading")

Add a host device to the container. Optional _permissions_ parameter can be used to specify device permissions by combining**r** for read, **w** for write, and **m** for **mknod**(2).

Example: **\--device=/dev/sdc:/dev/xvdc:rwm**.

Note: if _host-device_ is a symbolic link then it is resolved first. The container only stores the major and minor numbers of the host device.

Podman may load kernel modules required for using the specified device. The devices that Podman loads modules for when necessary are: /dev/fuse.

In rootless mode, the new device is bind mounted in the container from the host rather than Podman creating it within the container space. Because the bind mount retains its SELinux label on SELinux systems, the container can get permission denied when accessing the mounted device. Modify SELinux settings to allow containers to use all device labels via the following command:

$ sudo setsebool -P container\_use\_devices=true

Note: if the user only has access rights via a group, accessing the device from inside a rootless container fails. The **[crun(1)](https://github.com/containers/crun/tree/main/crun.1.md)** runtime offers a workaround for this by adding the option**\--annotation run.oci.keep\_original\_groups=1**.

## **\--disable-compression**, **\-D**[¶](#disable-compression-d "Link to this heading")

Don’t compress filesystem layers when building the image unless it is required by the location where the image is being written. This is the default setting, because image layers are compressed automatically when they are pushed to registries, and images being written to local storage only need to be decompressed again to be stored. Compression can be forced in all cases by specifying **\--disable-compression=false**.

## **\--disable-content-trust**[¶](#disable-content-trust "Link to this heading")

This is a Docker-specific option to disable image verification to a container registry and is not supported by Podman. This option is a NOOP and provided solely for scripting compatibility.

## **\--dns**\=_ipaddr_[¶](#dns-ipaddr "Link to this heading")

Set custom DNS servers.

This option can be used to override the DNS configuration passed to the container. Typically this is necessary when the host DNS configuration is invalid for the container (e.g., **127.0.0.1**). When this is the case the **\--dns** flag is necessary for every run.

The special value **none** can be specified to disable creation of _/etc/resolv.conf_ in the container by Podman. The _/etc/resolv.conf_ file in the image is then used without changes.

Note that **ipaddr** may be added directly to the container’s _/etc/resolv.conf_. This is not guaranteed though. For example, passing a custom network whose _dns\_enabled_ is set to _true_ to **\--network** will result in _/etc/resolv.conf_ only referring to the aardvark-dns server. aardvark-dns then forwards to the supplied **ipaddr** for all non-container name queries.

This option cannot be combined with **\--network** that is set to **none**.

Note: this option takes effect only during _RUN_ instructions in the build. It does not affect _/etc/resolv.conf_ in the final image.

## **\--dns-option**\=_option_[¶](#dns-option-option "Link to this heading")

Set custom DNS options to be used during the build.

## **\--dns-search**\=_domain_[¶](#dns-search-domain "Link to this heading")

Set custom DNS search domains to be used during the build.

## **\--env**\=_env\[=value\]_[¶](#env-env-value "Link to this heading")

Add a value (e.g. env=_value_) to the built image. Can be used multiple times. If neither `=` nor a _value_ are specified, but _env_ is set in the current environment, the value from the current environment is added to the image. To remove an environment variable from the built image, use the `--unsetenv`option.

## **\--file**, **\-f**\=_Containerfile_[¶](#file-f-containerfile "Link to this heading")

Specifies a Containerfile which contains instructions for building the image, either a local file or an **http** or **https** URL. If more than one Containerfile is specified, _FROM_ instructions are only be accepted from the last specified file.

If a build context is not specified, and at least one Containerfile is a local file, the directory in which it resides is used as the build context.

Specifying the option `-f -` causes the Containerfile contents to be read from stdin.

## **\--force-rm**[¶](#force-rm "Link to this heading")

Always remove intermediate containers after a build, even if the build fails (default true).

## **\--format**[¶](#format "Link to this heading")

Control the format for the built image’s manifest and configuration data. Recognized formats include _oci_ (OCI image-spec v1.0, the default) and_docker_ (version 2, using schema format 2 for the manifest).

Note: You can also override the default format by setting the BUILDAH\_FORMAT environment variable. `export BUILDAH_FORMAT=docker`

## **\--from**[¶](#from "Link to this heading")

Overrides the first `FROM` instruction within the Containerfile. If there are multiple FROM instructions in a Containerfile, only the first is changed.

With the remote podman client, not all container transports work as expected. For example, oci-archive:/x.tar references /x.tar on the remote machine instead of on the client. When using podman remote clients it is best to restrict use to _containers-storage_, and _docker:// transports_.

## **\--group-add**\=_group_ | _keep-groups_[¶](#group-add-group-keep-groups "Link to this heading")

Assign additional groups to the primary user running within the container process.

* `keep-groups` is a special flag that tells Podman to keep the supplementary group access.

Allows container to use the user’s supplementary group access. If file systems or devices are only accessible by the rootless user’s group, this flag tells the OCI runtime to pass the group access into the container. Currently only available with the `crun` OCI runtime. Note: `keep-groups` is exclusive, other groups cannot be specified with this flag. (Not available for remote commands, including Mac and Windows (excluding WSL2) machines)

## **\--help**, **\-h**[¶](#help-h "Link to this heading")

Print usage statement

## **\--hooks-dir**\=_path_[¶](#hooks-dir-path "Link to this heading")

Each \*.json file in the path configures a hook for buildah build containers. For more details on the syntax of the JSON files and the semantics of hook injection. Buildah currently support both the 1.0.0 and 0.1.0 hook schemas, although the 0.1.0 schema is deprecated.

This option may be set multiple times; paths from later options have higher precedence.

For the annotation conditions, buildah uses any annotations set in the generated OCI configuration.

For the bind-mount conditions, only mounts explicitly requested by the caller via --volume are considered. Bind mounts that buildah inserts by default (e.g. /dev/shm) are not considered.

If --hooks-dir is unset for root callers, Buildah currently defaults to /usr/share/containers/oci/hooks.d and /etc/containers/oci/hooks.d in order of increasing precedence. Using these defaults is deprecated. Migrate to explicitly setting --hooks-dir.

## **\--http-proxy**[¶](#http-proxy "Link to this heading")

By default proxy environment variables are passed into the container if set for the Podman process. This can be disabled by setting the value to **false**. The environment variables passed in include **http\_proxy**,**https\_proxy**, **ftp\_proxy**, **no\_proxy**, and also the upper case versions of those. This option is only needed when the host system must use a proxy but the container does not use any proxy. Proxy environment variables specified for the container in any other way overrides the values that have been passed through from the host. (Other ways to specify the proxy for the container include passing the values with the **\--env** flag, or hard coding the proxy environment at container build time.) When used with the remote client it uses the proxy environment variables that are set on the server process.

Defaults to **true**.

## **\--identity-label**[¶](#identity-label "Link to this heading")

Adds default identity label `io.buildah.version` if set. (default true).

## **\--ignorefile**[¶](#ignorefile "Link to this heading")

Path to an alternative .containerignore file.

## **\--iidfile**\=_ImageIDfile_[¶](#iidfile-imageidfile "Link to this heading")

Write the built image’s ID to the file. When `--platform` is specified more than once, attempting to use this option triggers an error.

## **\--iidfile-raw**\=_ImageIDfile_[¶](#iidfile-raw-imageidfile "Link to this heading")

Write the built image’s ID to the file without the algorithm prefix (e.g., `sha256:`). When `--platform` is specified more than once, attempting to use this option triggers an error.

## **\--inherit-annotations**\=_bool-value_[¶](#inherit-annotations-bool-value "Link to this heading")

Inherit the annotations from the base image or base stages. (default true). Use cases which set this flag to _false_ may need to do the same for the**\--created-annotation** flag.

## **\--inherit-labels**[¶](#inherit-labels "Link to this heading")

Inherit the labels from the base image or base stages. (default true).

## **\--ipc**\=_how_[¶](#ipc-how "Link to this heading")

Sets the configuration for IPC namespaces when handling `RUN` instructions. The configured value can be “” (the empty string) or “container” to indicate that a new IPC namespace is created, or it can be “host” to indicate that the IPC namespace in which `podman` itself is being run is reused, or it can be the path to an IPC namespace which is already in use by another process.

## **\--isolation**\=_type_[¶](#isolation-type "Link to this heading")

Controls what type of isolation is used for running processes as part of `RUN`instructions. Recognized types include _oci_ (OCI-compatible runtime, the default), _rootless_ (OCI-compatible runtime invoked using a modified configuration and its --rootless option enabled, with _\--no-new-keyring --no-pivot_ added to its _create_ invocation, with network and UTS namespaces disabled, and IPC, PID, and user namespaces enabled; the default for unprivileged users), and _chroot_ (an internal wrapper that leans more toward chroot(1) than container technology).

Note: You can also override the default isolation type by setting the BUILDAH\_ISOLATION environment variable. `export BUILDAH_ISOLATION=oci`

## **\--jobs**\=_number_[¶](#jobs-number "Link to this heading")

Run up to N concurrent stages in parallel. If the number of jobs is greater than 1, stdin is read from /dev/null. If 0 is specified, then there is no limit in the number of jobs that run in parallel.

## **\--label**\=_label_[¶](#label-label "Link to this heading")

Add an image _label_ (e.g. label=_value_) to the image metadata. Can be used multiple times.

Users can set a special LABEL **io.containers.capabilities=CAP1,CAP2,CAP3** in a Containerfile that specifies the list of Linux capabilities required for the container to run properly. This label specified in a container image tells Podman to run the container with just these capabilities. Podman launches the container with just the specified capabilities, as long as this list of capabilities is a subset of the default list.

If the specified capabilities are not in the default set, Podman prints an error message and runs the container with the default capabilities.

## **\--layer-label**\=_label\[=value\]_[¶](#layer-label-label-value "Link to this heading")

Add an intermediate image _label_ (e.g. label=_value_) to the intermediate image metadata. It can be used multiple times.

If _label_ is named, but neither `=` nor a `value` is provided, then the _label_ is set to an empty value.

## **\--layers**[¶](#layers "Link to this heading")

Cache intermediate images during the build process (Default is `true`).

Note: You can also override the default value of layers by setting the BUILDAH\_LAYERS environment variable. `export BUILDAH_LAYERS=true`

## **\--logfile**\=_filename_[¶](#logfile-filename "Link to this heading")

Log output which is sent to standard output and standard error to the specified file instead of to standard output and standard error. This option is not supported on the remote client, including Mac and Windows (excluding WSL2) machines.

## **\--logsplit**\=_bool-value_[¶](#logsplit-bool-value "Link to this heading")

If `--logfile` and `--platform` are specified, the `--logsplit` option allows end-users to split the log file for each platform into different files in the following format: `${logfile}_${platform-os}_${platform-arch}`. This option is not supported on the remote client, including Mac and Windows (excluding WSL2) machines.

## **\--manifest**\=_manifest_[¶](#manifest-manifest "Link to this heading")

Name of the manifest list to which the image is added. Creates the manifest list if it does not exist. This option is useful for building multi architecture images.

## **\--memory**, **\-m**\=_number\[unit\]_[¶](#memory-m-number-unit "Link to this heading")

Memory limit. A _unit_ can be **b** (bytes), **k** (kibibytes), **m** (mebibytes), or **g** (gibibytes).

Allows the memory available to a container to be constrained. If the host supports swap memory, then the **\-m** memory setting can be larger than physical RAM. If a limit of 0 is specified (not using **\-m**), the container’s memory is not limited. The actual limit may be rounded up to a multiple of the operating system’s page size (the value is very large, that’s millions of trillions).

This option is not supported on cgroups V1 rootless systems.

## **\--memory-swap**\=_number\[unit\]_[¶](#memory-swap-number-unit "Link to this heading")

A limit value equal to memory plus swap. A _unit_ can be **b** (bytes), **k** (kibibytes), **m** (mebibytes), or **g** (gibibytes).

Must be used with the **\-m** (**\--memory**) flag. The argument value must be larger than that of**\-m** (**\--memory**) By default, it is set to double the value of **\--memory**.

Set _number_ to **\-1** to enable unlimited swap.

This option is not supported on cgroups V1 rootless systems.

## **\--metadata-file**\=_MetadataFile_[¶](#metadata-file-metadatafile "Link to this heading")

Write information about the built image to the named file. When `--platform` is specified more than once, attempting to use this option triggers an error.

Note: This option is not supported in remote mode.

## **\--mount**\=_mount-specification_[¶](#mount-mount-specification "Link to this heading")

Adds this mount to each `RUN` command in a Containerfile before executing. For example:

`podman build --mount=type=secret,id=mysecret …`

and a Containerfile entry of:

`RUN cat /run/secrets/mysecret`

Has the same effect as:

`RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret`

## **\--network**\=_mode_, **\--net**[¶](#network-mode-net "Link to this heading")

Sets the configuration for network namespaces when handling `RUN` instructions.

Valid _mode_ values are:

* **none**: no networking.
* **host**: use the Podman host network stack. Note: the host mode gives the container full access to local system services such as D-bus and is therefore considered insecure.
* **ns:**_path_: path to a network namespace to join.
* **private**: create a new namespace for the container (default)
* **<network name|ID>**: Join the network with the given name or ID, e.g. use `--network mynet` to join the network with the name mynet. Only supported for rootful users.
* **pasta\[:OPTIONS,…\]**: use **pasta**(1) to create a user-mode networking stack.  
This is the default for rootless containers and only supported in rootless mode.  
By default, IPv4 and IPv6 addresses and routes, as well as the pod interface name, are copied from the host. If port forwarding isn’t configured, ports are forwarded dynamically as services are bound on either side (init namespace or container namespace). Port forwarding preserves the original source IP address. Options described in pasta(1) can be specified as comma-separated arguments.  
In terms of pasta(1) options, **\--config-net** is given by default, in order to configure networking when the container is started, and**\--no-map-gw** is also assumed by default, to avoid direct access from container to host using the gateway address. The latter can be overridden by passing **\--map-gw** in the pasta-specific options (despite not being an actual pasta(1) option).  
Also, **\-t none** and **\-u none** are passed to disable automatic port forwarding based on bound ports. Similarly, **\-T none** and**\-U none** are given to disable the same functionality from container to host.  
Some examples:  
   * **pasta:--map-gw**: Allow the container to directly reach the host using the gateway address.  
   * **pasta:--mtu,1500**: Specify a 1500 bytes MTU for the _tap_ interface in the container.  
   * **pasta:--ipv4-only,-a,10.0.2.0,-n,24,-g,10.0.2.2,--dns-forward,10.0.2.3,-m,1500,--no-ndp,--no-dhcpv6,--no-dhcp**: disable IPv6, assign `10.0.2.0/24` to the `tap0` interface in the container, with gateway `10.0.2.3`, enable DNS forwarder reachable at `10.0.2.3`, set MTU to 1500 bytes, disable NDP, DHCPv6 and DHCP support.  
   * **pasta:-I,tap0,--ipv4-only,-a,10.0.2.0,-n,24,-g,10.0.2.2,--dns-forward,10.0.2.3,--no-ndp,--no-dhcpv6,--no-dhcp**: same as above, but leave the MTU to 65520 bytes  
   * **pasta:-t,auto,-u,auto,-T,auto,-U,auto**: enable automatic port forwarding based on observed bound ports from both host and container sides  
   * **pasta:-T,5201**: enable forwarding of TCP port 5201 from container to host, using the loopback interface instead of the tap interface for improved performance

## **\--no-cache**[¶](#no-cache "Link to this heading")

Do not use existing cached images for the container build. Build from the start with a new set of cached layers.

## **\--no-hostname**[¶](#no-hostname "Link to this heading")

Do not create the _/etc/hostname_ file in the containers.

By default, Podman manages the _/etc/hostname_ file, adding the container’s own hostname. When the **\--no-hostname** option is set, the image’s _/etc/hostname_ will be preserved unmodified if it exists.

## **\--no-hosts**[¶](#no-hosts "Link to this heading")

Do not modify the `/etc/hosts` file in the container.

Podman assumes control over the container’s `/etc/hosts` file by default and adds entries for the container’s name (see **\--name** option) and hostname (see **\--hostname** option), the internal `host.containers.internal`and `host.docker.internal` hosts, as well as any hostname added using the**\--add-host** option. Refer to the **\--add-host** option for details. Passing**\--no-hosts** disables this, so that the image’s `/etc/hosts` file is kept unmodified. The same can be achieved globally by setting _no\_hosts=true_ in`containers.conf`.

This option conflicts with **\--add-host**.

## **\--omit-history**[¶](#omit-history "Link to this heading")

Omit build history information in the built image. (default false).

This option is useful for the cases where end users explicitly want to set `--omit-history` to omit the optional `History` from built images or when working with images built using build tools that do not include `History` information in their images.

## **\--os**\=_string_[¶](#os-string "Link to this heading")

Set the OS of the image to be built, and that of the base image to be pulled, if the build uses one, instead of using the current operating system of the build host. Unless overridden, subsequent lookups of the same image in the local storage matches this OS, regardless of the host.

## **\--os-feature**\=_feature_[¶](#os-feature-feature "Link to this heading")

Set the name of a required operating system _feature_ for the image which is built. By default, if the image is not based on _scratch_, the base image’s required OS feature list is kept, if the base image specified any. This option is typically only meaningful when the image’s OS is Windows.

If _feature_ has a trailing `-`, then the _feature_ is removed from the set of required features which is listed in the image.

## **\--os-version**\=_version_[¶](#os-version-version "Link to this heading")

Set the exact required operating system _version_ for the image which is built. By default, if the image is not based on _scratch_, the base image’s required OS version is kept, if the base image specified one. This option is typically only meaningful when the image’s OS is Windows, and is typically set in Windows base images, so using this option is usually unnecessary.

## **\--output**, **\-o**\=_output-opts_[¶](#output-o-output-opts "Link to this heading")

Output destination (format: type=local,dest=path)

The --output (or -o) option extends the default behavior of building a container image by allowing users to export the contents of the image as files on the local filesystem, which can be useful for generating local binaries, code generation, etc. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)

The value for --output is a comma-separated sequence of key=value pairs, defining the output type and options.

Supported _keys_ are:

* **dest**: Destination path for exported output. Valid value is absolute or relative path, `-` means the standard output.
* **type**: Defines the type of output to be used. Valid values is documented below.

Valid _type_ values are:

* **local**: write the resulting build files to a directory on the client-side.
* **tar**: write the resulting files as a single tarball (.tar).

If no type is specified, the value defaults to **local**. Alternatively, instead of a comma-separated sequence, the value of **\--output** can be just a destination (in the **dest** format) (e.g. `--output some-path`, `--output -`) where `--output some-path` is treated as if **type=local** and `--output -` is treated as if **type=tar**.

## **\--pid**\=_pid_[¶](#pid-pid "Link to this heading")

Sets the configuration for PID namespaces when handling `RUN` instructions. The configured value can be “” (the empty string) or “container” to indicate that a new PID namespace is created, or it can be “host” to indicate that the PID namespace in which `podman` itself is being run is reused, or it can be the path to a PID namespace which is already in use by another process.

## **\--platform**\=_os/arch\[/variant\]\[,…\]_[¶](#platform-os-arch-variant "Link to this heading")

Set the _os/arch_ of the built image (and its base image, when using one) to the provided value instead of using the current operating system and architecture of the host (for example `linux/arm`). Unless overridden, subsequent lookups of the same image in the local storage matches this platform, regardless of the host.

If `--platform` is set, then the values of the `--arch`, `--os`, and`--variant` options is overridden.

The `--platform` option can be specified more than once, or given a comma-separated list of values as its argument. When more than one platform is specified, the `--manifest` option is used instead of the `--tag`option.

Os/arch pairs are those used by the Go Programming Language. In several cases the _arch_ value for a platform differs from one produced by other tools such as the `arch` command. Valid OS and architecture name combinations are listed as values for $GOOS and $GOARCH at https://golang.org/doc/install/source#environment, and can also be found by running `go tool dist list`.

While `podman build` is happy to use base images and build images for any platform that exists, `RUN` instructions are unable to succeed without the help of emulation provided by packages like `qemu-user-static`.

## **\--pull**\=_policy_[¶](#pull-policy "Link to this heading")

Pull image policy. The default is **missing**.

* **always**: Always pull the image and throw an error if the pull fails.
* **missing**: Only pull the image when it does not exist in the local containers storage. Throw an error if no image is found and the pull fails.
* **never**: Never pull the image but use the one from the local containers storage. Throw an error when no image is found.
* **newer**: Pull if the image on the registry is newer than the one in the local containers storage. An image is considered to be newer when the digests are different. Comparing the time stamps is prone to errors. Pull errors are suppressed if a local image was found.

## **\--quiet**, **\-q**[¶](#quiet-q "Link to this heading")

Suppress informational output messages (which indicate which instruction is being processed, and the progress of the instruction). Print only the final error message or successful completion information, such as the image or container ID.

## **\--retry**\=_attempts_[¶](#retry-attempts "Link to this heading")

Number of times to retry pulling or pushing images between the registry and local storage in case of failure. Default is **3**.

## **\--retry-delay**\=_duration_[¶](#retry-delay-duration "Link to this heading")

Duration of delay between retry attempts when pulling or pushing images between the registry and local storage in case of failure. The default is to start at two seconds and then exponentially back off. The delay is used when this value is set, and no exponential back off occurs.

## **\--rewrite-timestamp**[¶](#rewrite-timestamp "Link to this heading")

When generating new layers for the image, ensure that no newly added content bears a timestamp later than the value used by the **\--source-date-epoch**flag, if one was provided, by replacing any timestamps which are later than that value, with that value.

## **\--rm**[¶](#rm "Link to this heading")

Remove intermediate containers after a successful build (default true).

## **\--runtime**\=_path_[¶](#runtime-path "Link to this heading")

The _path_ to an alternate OCI-compatible runtime, which is used to run commands specified by the **RUN** instruction.

Note: You can also override the default runtime by setting the BUILDAH\_RUNTIME environment variable. `export BUILDAH_RUNTIME=/usr/local/bin/runc`

## **\--runtime-flag**\=_flag_[¶](#runtime-flag-flag "Link to this heading")

Adds global flags for the container runtime. To list the supported flags, please consult the manpages of the selected container runtime.

Default runtime flags can be added in containers.conf.

Note: Do not pass the leading -- to the flag. To pass the runc flag --log-format json to buildah build, the option given is --runtime-flag log-format=json.

## **\--save-stages**[¶](#save-stages "Link to this heading")

Preserve intermediate stage images instead of removing them after the build completes (Default is `false`). By default, Buildah removes intermediate stage images to save space. This option keeps those images, which can be useful for debugging multi-stage builds or for reusing intermediate stages in subsequent builds.

`--save-stages` can be used with `--layers` and subsequent builds with `--layers` can use the preserved intermediate layers as cache.

When combined with `--stage-labels`, all stage images (including the final image) will include metadata labels for easier identification and management.

## **\--sbom**\=_preset_[¶](#sbom-preset "Link to this heading")

Generate SBOMs (Software Bills Of Materials) for the output image by scanning the working container and build contexts using the named combination of scanner image, scanner commands, and merge strategy. Must be specified with one or more of **\--sbom-image-output**, **\--sbom-image-purl-output**, **\--sbom-output**, and **\--sbom-purl-output**. Recognized presets, and the set of options which they equate to:

* “syft”, “syft-cyclonedx”: --sbom-scanner-image=ghcr.io/anchore/syft --sbom-scanner-command=”/syft scan -q dir:{ROOTFS} --output cyclonedx-json={OUTPUT}” --sbom-scanner-command=”/syft scan -q dir:{CONTEXT} --output cyclonedx-json={OUTPUT}” --sbom-merge-strategy=merge-cyclonedx-by-component-name-and-version
* “syft-spdx”: --sbom-scanner-image=ghcr.io/anchore/syft --sbom-scanner-command=”/syft scan -q dir:{ROOTFS} --output spdx-json={OUTPUT}” --sbom-scanner-command=”/syft scan -q dir:{CONTEXT} --output spdx-json={OUTPUT}” --sbom-merge-strategy=merge-spdx-by-package-name-and-versioninfo
* “trivy”, “trivy-cyclonedx”: --sbom-scanner-image=ghcr.io/aquasecurity/trivy --sbom-scanner-command=”trivy filesystem -q {ROOTFS} --format cyclonedx --output {OUTPUT}” --sbom-scanner-command=”trivy filesystem -q {CONTEXT} --format cyclonedx --output {OUTPUT}” --sbom-merge-strategy=merge-cyclonedx-by-component-name-and-version
* “trivy-spdx”: --sbom-scanner-image=ghcr.io/aquasecurity/trivy --sbom-scanner-command=”trivy filesystem -q {ROOTFS} --format spdx-json --output {OUTPUT}” --sbom-scanner-command=”trivy filesystem -q {CONTEXT} --format spdx-json --output {OUTPUT}” --sbom-merge-strategy=merge-spdx-by-package-name-and-versioninfo

## **\--sbom-image-output**\=_path_[¶](#sbom-image-output-path "Link to this heading")

When generating SBOMs, store the generated SBOM in the specified path in the output image. There is no default.

## **\--sbom-image-purl-output**\=_path_[¶](#sbom-image-purl-output-path "Link to this heading")

When generating SBOMs, scan them for PURL ([package URL](https://github.com/package-url/purl-spec/blob/master/PURL-SPECIFICATION.rst)) information, and save a list of found PURLs to the specified path in the output image. There is no default.

## **\--sbom-merge-strategy**\=_method_[¶](#sbom-merge-strategy-method "Link to this heading")

If more than one **\--sbom-scanner-command** value is being used, use the specified method to merge the output from later commands with output from earlier commands. Recognized values include:

* cat Concatenate the files.
* merge-cyclonedx-by-component-name-and-version Merge the “component” fields of JSON documents, ignoring values from documents when the combination of their “name” and “version” values is already present. Documents are processed in the order in which they are generated, which is the order in which the commands that generate them were specified.
* merge-spdx-by-package-name-and-versioninfo Merge the “package” fields of JSON documents, ignoring values from documents when the combination of their “name” and “versionInfo” values is already present. Documents are processed in the order in which they are generated, which is the order in which the commands that generate them were specified.

## **\--sbom-output**\=_file_[¶](#sbom-output-file "Link to this heading")

When generating SBOMs, store the generated SBOM in the named file on the local filesystem. There is no default.

## **\--sbom-purl-output**\=_file_[¶](#sbom-purl-output-file "Link to this heading")

When generating SBOMs, scan them for PURL ([package URL](https://github.com/package-url/purl-spec/blob/master/PURL-SPECIFICATION.rst)) information, and save a list of found PURLs to the named file in the local filesystem. There is no default.

## **\--sbom-scanner-command**\=_image_[¶](#sbom-scanner-command-image "Link to this heading")

Generate SBOMs by running the specified command from the scanner image. If multiple commands are specified, they are run in the order in which they are specified. These text substitutions are performed:

* {ROOTFS} The root of the built image’s filesystem, bind mounted.
* {CONTEXT} The build context and additional build contexts, bind mounted.
* {OUTPUT} The name of a temporary output file, to be read and merged with others or copied elsewhere.

## **\--sbom-scanner-image**\=_image_[¶](#sbom-scanner-image-image "Link to this heading")

Generate SBOMs using the specified scanner image.

## **\--secret**\=**id=id\[,src=_envOrFile_\]\[,env=_ENV_\]\[,type=_file_ | _env_\]**[¶](#secret-id-id-src-envorfile-env-env-type-file-env "Link to this heading")

Pass secret information to be used in the Containerfile for building images in a safe way that will not end up stored in the final image, or be seen in other stages. The value of the secret will be read from an environment variable or file named by the “id” option, or named by the “src” option if it is specified, or from an environment variable specified by the “env” option. See [EXAMPLES](#examples). The secret will be mounted in the container at `/run/secrets/id` by default.

To later use the secret, use the --mount flag in a `RUN` instruction within a `Containerfile`:

`RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret`

The location of the secret in the container can be overridden using the “target”, “dst”, or “destination” option of the `RUN --mount` flag.

`RUN --mount=type=secret,id=mysecret,target=/run/secrets/myothersecret cat /run/secrets/myothersecret`

Note: changing the contents of secret files will not trigger a rebuild of layers that use said secrets.

## **\--security-opt**\=_option_[¶](#security-opt-option "Link to this heading")

Security Options

* `apparmor=unconfined` : Turn off apparmor confinement for the container
* `apparmor=alternate-profile` : Set the apparmor confinement profile for the container
* `label=user:USER` : Set the label user for the container processes
* `label=role:ROLE` : Set the label role for the container processes
* `label=type:TYPE` : Set the label process type for the container processes
* `label=level:LEVEL` : Set the label level for the container processes
* `label=filetype:TYPE` : Set the label file type for the container files
* `label=disable` : Turn off label separation for the container
* `no-new-privileges` : Disable container processes from gaining additional privileges
* `seccomp=unconfined` : Turn off seccomp confinement for the container
* `seccomp=profile.json` : JSON file to be used as the seccomp filter for the container.

## **\--shm-size**\=_number\[unit\]_[¶](#shm-size-number-unit "Link to this heading")

Size of _/dev/shm_. A _unit_ can be **b** (bytes), **k** (kibibytes), **m** (mebibytes), or **g** (gibibytes). If the unit is omitted, the system uses bytes. If the size is omitted, the default is **64m**. When _size_ is **0**, there is no limit on the amount of memory used for IPC by the container. This option conflicts with **\--ipc=host**.

## **\--sign-by**\=_fingerprint_[¶](#sign-by-fingerprint "Link to this heading")

Sign the image using a GPG key with the specified FINGERPRINT. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines,)

## **\--skip-unused-stages**[¶](#skip-unused-stages "Link to this heading")

Skip stages in multi-stage builds which don’t affect the target stage. (Default: **true**).

## **\--source-date-epoch**\=_seconds_[¶](#source-date-epoch-seconds "Link to this heading")

Set the “created” timestamp for the built image to this number of seconds since the epoch (Unix time 0, i.e., 00:00:00 UTC on 1 January 1970) (default is to use the value set in the `SOURCE_DATE_EPOCH` environment variable, or the current time if it is not set).

The “created” timestamp is written into the image’s configuration and manifest when the image is committed, so running the same build two different times will ordinarily produce images with different sha256 hashes, even if no other changes were made to the Containerfile and build context.

When this flag is set, a `SOURCE_DATE_EPOCH` build arg will provide its value for a stage in which it is declared.

When this flag is set, the image configuration’s “created” timestamp is always set to the time specified, which should allow for identical images to be built at different times using the same set of inputs.

When this flag is set, output written as specified to the **\--output** flag will bear exactly the specified timestamp.

Conflicts with the similar **\--timestamp** flag, which also sets its specified time on the contents of new layers.

## **\--source-policy-file**\=_pathname_[¶](#source-policy-file-pathname "Link to this heading")

Specifies the path to a BuildKit-compatible source policy JSON file. When specified, source references (e.g., base images in FROM instructions) are evaluated against the policy rules before being used.

Source policies allow controlling which images can be used as base images and optionally converting image references (e.g., pinning tags to specific digests) without modifying Containerfiles. This is useful for enforcing organizational policies and ensuring build reproducibility.

The policy file is a JSON document containing an array of rules. Each rule has:

* **action**: The action to take when the rule matches. Valid actions are:  
   * **ALLOW**: Explicitly allow the source (no transformation).  
   * **DENY**: Block the source and fail the build.  
   * **CONVERT**: Transform the source to a different reference specified in `updates`.
* **selector**: Specifies which sources the rule applies to.  
   * **identifier**: The source identifier to match (e.g., `docker-image://docker.io/library/alpine:latest`).  
   * **matchType**: How to match the identifier. Valid types are `EXACT` and `WILDCARD` (supports `*` and `?` glob patterns). Defaults to `WILDCARD` if not specified.
* **updates**: For `CONVERT` actions, specifies the replacement identifier.

Rules are evaluated in order; the first matching rule wins. If no rule matches, the source is allowed by default.

Note: Source policy CONVERT rules are processed after **\--build-context** substitutions but before any substitutions specified in **containers-registries.conf(5)**. This provides multiple ways to override which base image is used for a particular stage, in order of precedence: `--build-context`, then source policy, then registries.conf.

Example policy file that pins alpine:latest to a specific digest:

{
  "rules": [
    {
      "action": "CONVERT",
      "selector": {
        "identifier": "docker-image://docker.io/library/alpine:latest"
      },
      "updates": {
        "identifier": "docker-image://docker.io/library/alpine@sha256:..."
      }
    }
  ]
}

Example policy file that denies all ubuntu images:

{
  "rules": [
    {
      "action": "DENY",
      "selector": {
        "identifier": "docker-image://docker.io/library/ubuntu:*",
        "matchType": "WILDCARD"
      }
    }
  ]
}

## **\--squash**[¶](#squash "Link to this heading")

Squash all of the image’s new layers into a single new layer; any preexisting layers are not squashed.

## **\--squash-all**[¶](#squash-all "Link to this heading")

Squash all of the new image’s layers (including those inherited from a base image) into a single new layer.

## **\--ssh**\=_default_ | _id\[=socket>_[¶](#ssh-default-id-socket "Link to this heading")

SSH agent socket or keys to expose to the build. The socket path can be left empty to use the value of `default=$SSH_AUTH_SOCK`

To later use the ssh agent, use the --mount option in a `RUN` instruction within a `Containerfile`:

`RUN --mount=type=ssh,id=id mycmd`

## **\--stage-labels**[¶](#stage-labels "Link to this heading")

Add metadata labels to all intermediate stage images of the multistage build, including the final image (Default is `false`). This option requires `--save-stages` to be enabled.

When enabled, all intermediate stage images and final image will be labeled with:

* `io.buildah.stage.name`: The stage alias (from `FROM ... AS alias`), or stage position if no alias is specified
* `io.buildah.stage.base`: The base image used by this stage (pullspec or image ID when stage uses another stage as base)

These labels make it easier to identify, query, and manage images from multi-stage builds.

## **\--stdin**[¶](#stdin "Link to this heading")

Pass stdin into the RUN containers. Sometime commands being RUN within a Containerfile want to request information from the user. For example apt asking for a confirmation for install. Use --stdin to be able to interact from the terminal during the build.

## **\--tag**, **\-t**\=_imageName_[¶](#tag-t-imagename "Link to this heading")

Specifies the name which is assigned to the resulting image if the build process completes successfully. If _imageName_ does not include a registry name, the registry name _localhost_ is prepended to the image name.

## **\--target**\=_stageName_[¶](#target-stagename "Link to this heading")

Set the target build stage to build. When building a Containerfile with multiple build stages, --target can be used to specify an intermediate build stage by name as the final stage for the resulting image. Commands after the target stage is skipped.

## **\--timestamp**\=_seconds_[¶](#timestamp-seconds "Link to this heading")

Set the create timestamp to seconds since epoch to allow for deterministic builds (defaults to current time). By default, the created timestamp is changed and written into the image manifest with every commit, causing the image’s sha256 hash to be different even if the sources are exactly the same otherwise. When --timestamp is set, the created timestamp is always set to the time specified and therefore not changed, allowing the image’s sha256 hash to remain the same. All files committed to the layers of the image is created with the timestamp.

If the only instruction in a Containerfile is `FROM`, this flag has no effect.

## **\--tls-verify**[¶](#tls-verify "Link to this heading")

Require HTTPS and verify certificates when contacting registries (default: **true**). If explicitly set to **true**, TLS verification is used. If set to **false**, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in **[containers-registries.conf(5)](https://github.com/containers/image/blob/main/docs/containers-registries.conf.5.md)**

## **\--ulimit**\=_type=soft-limit\[:hard-limit\]_[¶](#ulimit-type-soft-limit-hard-limit "Link to this heading")

Specifies resource limits to apply to processes launched when processing `RUN` instructions. This option can be specified multiple times. Recognized resource types include: “core”: maximum core dump size (ulimit -c) “cpu”: maximum CPU time (ulimit -t) “data”: maximum size of a process’s data segment (ulimit -d) “fsize”: maximum size of new files (ulimit -f) “locks”: maximum number of file locks (ulimit -x) “memlock”: maximum amount of locked memory (ulimit -l) “msgqueue”: maximum amount of data in message queues (ulimit -q) “nice”: niceness adjustment (nice -n, ulimit -e) “nofile”: maximum number of open files (ulimit -n) “nproc”: maximum number of processes (ulimit -u) “rss”: maximum size of a process’s (ulimit -m) “rtprio”: maximum real-time scheduling priority (ulimit -r) “rttime”: maximum amount of real-time execution between blocking syscalls “sigpending”: maximum number of pending signals (ulimit -i) “stack”: maximum stack size (ulimit -s)

## **\--unsetannotation**\=_annotation_[¶](#unsetannotation-annotation "Link to this heading")

Unset the image annotation, causing the annotation not to be inherited from the base image.

## **\--unsetenv**\=_env_[¶](#unsetenv-env "Link to this heading")

Unset environment variables from the final image.

## **\--unsetlabel**\=_label_[¶](#unsetlabel-label "Link to this heading")

Unset the image label, causing the label not to be inherited from the base image.

## **\--userns**\=_how_[¶](#userns-how "Link to this heading")

Sets the configuration for user namespaces when handling `RUN` instructions. The configured value can be “” (the empty string) or “container” to indicate that a new user namespace is created, it can be “host” to indicate that the user namespace in which `podman` itself is being run is reused, or it can be the path to a user namespace which is already in use by another process.

## **\--userns-gid-map**\=_mapping_[¶](#userns-gid-map-mapping "Link to this heading")

Directly specifies a GID mapping to be used to set ownership, at the filesystem level, on the working container’s contents. Commands run when handling `RUN` instructions defaults to being run in their own user namespaces, configured using the UID and GID maps.

Entries in this map take the form of one or more triples of a starting in-container GID, a corresponding starting host-level GID, and the number of consecutive IDs which the map entry represents.

This option overrides the _remap-gids_ setting in the _options_ section of /etc/containers/storage.conf.

If this option is not specified, but a global --userns-gid-map setting is supplied, settings from the global option is used.

If none of --userns-uid-map-user, --userns-gid-map-group, or --userns-gid-map are specified, but --userns-uid-map is specified, the GID map is set to use the same numeric values as the UID map.

## **\--userns-gid-map-group**\=_group_[¶](#userns-gid-map-group-group "Link to this heading")

Specifies that a GID mapping to be used to set ownership, at the filesystem level, on the working container’s contents, can be found in entries in the `/etc/subgid` file which correspond to the specified group. Commands run when handling `RUN` instructions defaults to being run in their own user namespaces, configured using the UID and GID maps. If --userns-uid-map-user is specified, but --userns-gid-map-group is not specified, `podman` assumes that the specified user name is also a suitable group name to use as the default setting for this option.

**NOTE:** When this option is specified by a rootless user, the specified mappings are relative to the rootless user namespace in the container, rather than being relative to the host as it is when run rootful.

## **\--userns-uid-map**\=_mapping_[¶](#userns-uid-map-mapping "Link to this heading")

Directly specifies a UID mapping to be used to set ownership, at the filesystem level, on the working container’s contents. Commands run when handling `RUN` instructions default to being run in their own user namespaces, configured using the UID and GID maps.

Entries in this map take the form of one or more triples of a starting in-container UID, a corresponding starting host-level UID, and the number of consecutive IDs which the map entry represents.

This option overrides the _remap-uids_ setting in the _options_ section of /etc/containers/storage.conf.

If this option is not specified, but a global --userns-uid-map setting is supplied, settings from the global option is used.

If none of --userns-uid-map-user, --userns-gid-map-group, or --userns-uid-map are specified, but --userns-gid-map is specified, the UID map is set to use the same numeric values as the GID map.

## **\--userns-uid-map-user**\=_user_[¶](#userns-uid-map-user-user "Link to this heading")

Specifies that a UID mapping to be used to set ownership, at the filesystem level, on the working container’s contents, can be found in entries in the `/etc/subuid` file which correspond to the specified user. Commands run when handling `RUN` instructions defaults to being run in their own user namespaces, configured using the UID and GID maps. If --userns-gid-map-group is specified, but --userns-uid-map-user is not specified, `podman` assumes that the specified group name is also a suitable user name to use as the default setting for this option.

**NOTE:** When this option is specified by a rootless user, the specified mappings are relative to the rootless user namespace in the container, rather than being relative to the host as it is when run rootful.

## **\--uts**\=_how_[¶](#uts-how "Link to this heading")

Sets the configuration for UTS namespaces when handling `RUN` instructions. The configured value can be “” (the empty string) or “container” to indicate that a new UTS namespace to be created, or it can be “host” to indicate that the UTS namespace in which `podman` itself is being run is reused, or it can be the path to a UTS namespace which is already in use by another process.

## **\--variant**\=_variant_[¶](#variant-variant "Link to this heading")

Set the architecture variant of the image to be built, and that of the base image to be pulled, if the build uses one, to the provided value instead of using the architecture variant of the build host.

## **\--volume**, **\-v**\=_\[HOST-DIR:CONTAINER-DIR\[:OPTIONS\]\]_[¶](#volume-v-host-dir-container-dir-options "Link to this heading")

Mount a host directory into containers when executing RUN instructions during the build.

The `OPTIONS` are a comma-separated list and can be one or more of:

* \[rw|ro\]
* \[z|Z|O\]
* \[U\]
* \[`[r]shared`|`[r]slave`|`[r]private`\][\[1\]](#Footnote1)

The `CONTAINER-DIR` must be an absolute path such as `/src/docs`. The `HOST-DIR`must be an absolute path as well. Podman bind-mounts the `HOST-DIR` to the specified path when processing RUN instructions.

You can specify multiple **\-v** options to mount one or more mounts.

You can add the `:ro` or `:rw` suffix to a volume to mount it read-only or read-write mode, respectively. By default, the volumes are mounted read-write. See examples.

`Chowning Volume Mounts`

By default, Podman does not change the owner and group of source volume directories mounted. When running using user namespaces, the UID and GID inside the namespace may correspond to another UID and GID on the host.

The `:U` suffix tells Podman to use the correct host UID and GID based on the UID and GID within the namespace, to change recursively the owner and group of the source volume.

**Warning** use with caution since this modifies the host filesystem.

`Labeling Volume Mounts`

Labeling systems like SELinux require that proper labels are placed on volume content mounted into a container. Without a label, the security system might prevent the processes running inside the container from using the content. By default, Podman does not change the labels set by the OS.

To change a label in the container context, add one of these two suffixes`:z` or `:Z` to the volume mount. These suffixes tell Podman to relabel file objects on the shared volumes. The `z` option tells Podman that two containers share the volume content. As a result, Podman labels the content with a shared content label. Shared volume labels allow all containers to read/write content. The `Z` option tells Podman to label the content with a private unshared label. Only the current container can use a private volume.

Note: Do not relabel system files and directories. Relabeling system content might cause other confined services on the host machine to fail. For these types of containers, disabling SELinux separation is recommended. The option`--security-opt label=disable` disables SELinux separation for the container. For example, if a user wanted to volume mount their entire home directory into the build containers, they need to disable SELinux separation.

$ podman build --security-opt label=disable -v $HOME:/home/user .

`Overlay Volume Mounts`

The `:O` flag tells Podman to mount the directory from the host as a temporary storage using the Overlay file system. The `RUN` command containers are allowed to modify contents within the mountpoint and are stored in the container storage in a separate directory. In Overlay FS terms the source directory is the lower, and the container storage directory is the upper. Modifications to the mount point are destroyed when the `RUN` command finishes executing, similar to a tmpfs mount point.

Any subsequent execution of `RUN` commands sees the original source directory content, any changes from previous RUN commands no longer exists.

One use case of the `overlay` mount is sharing the package cache from the host into the container to allow speeding up builds.

Note:

* Overlay mounts are not currently supported in rootless mode.
* The `O` flag is not allowed to be specified with the `Z` or `z` flags. Content mounted into the container is labeled with the private label. On SELinux systems, labels in the source directory needs to be readable by the container label. If not, SELinux container separation must be disabled for the container to work.
* Modification of the directory volume mounted into the container with an overlay mount can cause unexpected failures. Do not modify the directory until the container finishes running.

By default bind mounted volumes are `private`. That means any mounts done inside containers are not be visible on the host and vice versa. This behavior can be changed by specifying a volume mount propagation property.

When the mount propagation policy is set to `shared`, any mounts completed inside the container on that volume is visible to both the host and container. When the mount propagation policy is set to `slave`, one way mount propagation is enabled and any mounts completed on the host for that volume is visible only inside of the container. To control the mount propagation property of volume use the `:[r]shared`, `:[r]slave` or `:[r]private`propagation flag. For mount propagation to work on the source mount point (mount point where source dir is mounted on) has to have the right propagation properties. For shared volumes, the source mount point has to be shared. And for slave volumes, the source mount has to be either shared or slave. [\[1\]](#Footnote1)

Use `df <source-dir>` to determine the source mount and then use`findmnt -o TARGET,PROPAGATION <source-mount-dir>` to determine propagation properties of source mount, if `findmnt` utility is not available, the source mount point can be determined by looking at the mount entry in`/proc/self/mountinfo`. Look at `optional fields` and see if any propagation properties are specified.`shared:X` means the mount is `shared`, `master:X` means the mount is `slave`and if nothing is there that means the mount is `private`. [\[1\]](#Footnote1)

To change propagation properties of a mount point use the `mount` command. For example, to bind mount the source directory `/foo` do`mount --bind /foo /foo` and `mount --make-private --make-shared /foo`. This converts /foo into a `shared` mount point. The propagation properties of the source mount can be changed directly. For instance if `/` is the source mount for `/foo`, then use `mount --make-shared /` to convert `/` into a`shared` mount.

# EXAMPLES[¶](#examples "Link to this heading")

## Build an image using local Containerfiles[¶](#build-an-image-using-local-containerfiles "Link to this heading")

Build image using Containerfile with content from current directory:

$ podman build .

Build image using specified Containerfile with content from current directory:

$ podman build -f Containerfile.simple .

Build image using Containerfile from stdin with content from current directory:

$ cat $HOME/Containerfile | podman build -f - .

Build image using multiple Containerfiles with content from current directory:

$ podman build -f Containerfile.simple -f Containerfile.notsosimple .

Build image with specified Containerfile with content from $HOME directory. Note `cpp` is applied to Containerfile.in before processing as Containerfile:

$ podman build -f Containerfile.in $HOME

Build image with the specified tag with Containerfile and content from current directory:

$ podman build -t imageName .

Build image ignoring registry verification for any images pulled via the Containerfile:

$ podman build --tls-verify=false -t imageName .

Build image with the specified logging format:

$ podman build --runtime-flag log-format=json .

Build image using debug mode for logging:

$ podman build --runtime-flag debug .

Build image using specified registry attributes when pulling images from the selected Containerfile:

$ podman build --authfile /tmp/auths/myauths.json --cert-dir $HOME/auth --tls-verify=true --creds=username:password -t imageName -f Containerfile.simple .

Build image using specified resource controls when running containers during the build:

$ podman build --memory 40m --cpu-period 10000 --cpu-quota 50000 --ulimit nofile=1024:1028 -t imageName .

Build image using specified SELinux labels and cgroup config running containers during the build:

$ podman build --security-opt label=level:s0:c100,c200 --cgroup-parent /path/to/cgroup/parent -t imageName .

Build image with read-only and SELinux relabeled volume mounted from the host into running containers during the build:

$ podman build --volume /home/test:/myvol:ro,Z -t imageName .

Build image with overlay volume mounted from the host into running containers during the build:

$ podman build -v /var/lib/yum:/var/lib/yum:O -t imageName .

Build image using layers and then removing intermediate containers even if the build fails.

$ podman build --layers --force-rm -t imageName .

Build image ignoring cache and not removing intermediate containers even if the build succeeds:

$ podman build --no-cache --rm=false -t imageName .

Build image using the specified network when running containers during the build:

$ podman build --network mynet .

Build an image using a secret stored in an environment variable or file named `mysecret` to be used with the instruction `RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret`:

$ podman build --secret=id=mysecret .

Build an image using a secret stored in an environment variable named `MYSECRET` to be used with the instruction `RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret`:

$ podman build --secret=id=mysecret,env=MYSECRET .
$ podman build --secret=id=mysecret,src=MYSECRET,type=env .

Build an image using a secret stored in a file named `.mysecret` to be used with the instruction `RUN --mount=type=secret,id=mysecret cat /run/secrets/mysecret`:

$ podman build --secret=id=mysecret,src=.mysecret .
$ podman build --secret=id=mysecret,src=.mysecret,type=file .

## Building a multi-architecture image using the --manifest option (requires emulation software)[¶](#building-a-multi-architecture-image-using-the-manifest-option-requires-emulation-software "Link to this heading")

Build image using the specified architectures and link to a single manifest on successful completion:

$ podman build --arch arm --manifest myimage /tmp/mysrc
$ podman build --arch amd64 --manifest myimage /tmp/mysrc
$ podman build --arch s390x --manifest myimage /tmp/mysrc

Similarly build using a single command

$ podman build --platform linux/s390x,linux/ppc64le,linux/amd64 --manifest myimage /tmp/mysrc

Build image using multiple specified architectures and link to single manifest on successful completion:

$ podman build --platform linux/arm64 --platform linux/amd64 --manifest myimage /tmp/mysrc

## Building an image using a URL, Git repo, or archive[¶](#building-an-image-using-a-url-git-repo-or-archive "Link to this heading")

The build context directory can be specified as a URL to a Containerfile, a Git repository, or URL to an archive. If the URL is a Containerfile, it is downloaded to a temporary location and used as the context. When a Git repository is set as the URL, the repository is cloned locally to a temporary location and then used as the context. Lastly, if the URL is an archive, it is downloaded to a temporary location and extracted before being used as the context.

### Building an image using a URL to a Containerfile[¶](#building-an-image-using-a-url-to-a-containerfile "Link to this heading")

Build image from Containerfile downloaded into temporary location used as the build context:

$ podman build https://10.10.10.1/podman/Containerfile

### Building an image using a Git repository[¶](#building-an-image-using-a-git-repository "Link to this heading")

Podman clones the specified GitHub repository to a temporary location and uses it as the context. The Containerfile at the root of the repository is used and it only works if the GitHub repository is a dedicated repository.

Build image from specified git repository downloaded into temporary location used as the build context:

$ podman build -t hello  https://github.com/containers/PodmanHello.git
$ podman run hello

Note: GitHub does not support using `git://` for performing `clone` operation due to recent changes in their security guidance (https://github.blog/2021-09-01-improving-git-protocol-security-github/). Use an `https://` URL if the source repository is hosted on GitHub.

### Building an image using a URL to an archive[¶](#building-an-image-using-a-url-to-an-archive "Link to this heading")

Podman fetches the archive file, decompresses it, and uses its contents as the build context. The Containerfile at the root of the archive and the rest of the archive are used as the context of the build. Passing the`-f PATH/Containerfile` option as well tells the system to look for that file inside the contents of the archive.

$ podman build -f dev/Containerfile https://10.10.10.1/podman/context.tar.gz

Note: supported compression formats are ‘xz’, ‘bzip2’, ‘gzip’ and ‘identity’ (no compression).

# Files[¶](#files "Link to this heading")

## .containerignore/.dockerignore[¶](#containerignore-dockerignore "Link to this heading")

If the file _.containerignore_ or _.dockerignore_ exists in the context directory,`podman build` reads its contents. Use the `--ignorefile` option to override the .containerignore path location. Podman uses the content to exclude files and directories from the context directory, when executing COPY and ADD directives in the Containerfile/Dockerfile

The .containerignore and .dockerignore files use the same syntax; if both are in the context directory, podman build only uses .containerignore.

Users can specify a series of Unix shell globs in a .containerignore file to identify files/directories to exclude.

Podman supports a special wildcard string `**` which matches any number of directories (including zero). For example, \*\*/\*.go excludes all files that end with .go that are found in all directories.

Example .containerignore file:

# exclude this content for image
*/*.c
**/output*
src

`*/*.c`Excludes files and directories whose names ends with .c in any top level subdirectory. For example, the source file include/rootless.c.

`**/output*`Excludes files and directories starting with `output` from any directory.

`src`Excludes files named src and the directory src as well as any content in it.

Lines starting with ! (exclamation mark) can be used to make exceptions to exclusions. The following is an example .containerignore file that uses this mechanism:

*.doc
!Help.doc

Exclude all doc files except Help.doc from the image.

This functionality is compatible with the handling of .containerignore files described here: **[containerignore(5)](https://github.com/containers/container-libs/blob/main/common/docs/containerignore.5.md)**

## registries.conf (`/etc/containers/registries.conf`)[¶](#registries-conf-etc-containers-registries-conf "Link to this heading")

registries.conf is the configuration file which specifies which container registries is consulted when completing image names which do not include a registry or domain portion. See **[containers-registries.conf(5)](https://github.com/containers/image/blob/main/docs/containers-registries.conf.5.md)**

# Troubleshooting[¶](#troubleshooting "Link to this heading")

## lastlog sparse file[¶](#lastlog-sparse-file "Link to this heading")

Using a useradd command within a Containerfile with a large UID/GID creates a large sparse file `/var/log/lastlog`. This can cause the build to hang forever. Go language does not support sparse files correctly, which can lead to some huge files being created in the container image.

When using the `useradd` command within the build script, pass the`--no-log-init or -l` option to the `useradd` command. This option tells useradd to stop creating the lastlog file.

# SEE ALSO[¶](#see-also "Link to this heading")

**[podman(1)](https://docs.podman.io/en/latest/markdown/podman.1.html)**, **[buildah(1)](https://github.com/containers/buildah/blob/main/docs/buildah.1.md)**, **[containers-certs.d(5)](https://github.com/containers/image/blob/main/docs/containers-certs.d.5.md)**, **[containers-registries.conf(5)](https://github.com/containers/image/blob/main/docs/containers-registries.conf.5.md)**, **[crun(1)](https://github.com/containers/crun/blob/main/crun.1.md)**, **[runc(8)](https://github.com/opencontainers/runc/blob/main/man/runc.8.md)**, **[useradd(8)](https://www.unix.com/man-page/redhat/8/useradd)**, **[podman-ps(1)](https://docs.podman.io/en/latest/markdown/podman-ps.1.html)**, **[podman-rm(1)](https://docs.podman.io/en/latest/markdown/podman-rm.1.html)**, **[Containerfile(5)](https://github.com/containers/container-libs/blob/main/common/docs/Containerfile.5.md)**, **[containerignore(5)](https://github.com/containers/container-libs/blob/main/common/docs/containerignore.5.md)**

## Troubleshooting[¶](#id1 "Link to this heading")

See [podman-troubleshooting(7)](https://github.com/containers/podman/blob/main/troubleshooting.md)for solutions to common issues.

See [podman-rootless(7)](https://github.com/containers/podman/blob/main/rootless.md)for rootless issues.

# HISTORY[¶](#history "Link to this heading")

Aug 2020, Additional options and .containerignore added by Dan Walsh `<dwalsh@redhat.com>`

May 2018, Minor revisions added by Joe Doss `<joe@solidadmin.com>`

December 2017, Originally compiled by Tom Sweeney `<tsweeney@redhat.com>`

# FOOTNOTES[¶](#footnotes "Link to this heading")

1: The Podman project is committed to inclusivity, a core value of open source. The `master` and `slave` mount propagation terminology used here is problematic and divisive, and needs to be changed. However, these terms are currently used within the Linux kernel and must be used as-is at this time. When the kernel maintainers rectify this usage, Podman will follow suit immediately.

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

 ©2019, team. | Powered by [Sphinx 9.0.4](https://www.sphinx-doc.org/) & [Alabaster 1.0.0](https://alabaster.readthedocs.io) |[Page source](https://docs.podman.io/en/latest/%5Fsources/markdown/podman-build.1.md.txt)
