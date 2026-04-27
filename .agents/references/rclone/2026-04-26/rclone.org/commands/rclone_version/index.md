<!--
source: https://rclone.org/commands/rclone_version/
retrieved: 2026-04-26T21:16:26.440564+00:00
final_url: https://rclone.org/commands/rclone_version/
content_type: text/html
-->

# rclone version

added in v1.33

# rclone version

Show the version number.

## Synopsis

Show the rclone version number, the go version, the build target OS and architecture, the runtime OS and kernel version and bitness, build tags and the type of executable (static or dynamic).

For example:

```
$ rclone version
rclone v1.55.0
- os/version: ubuntu 18.04 (64 bit)
- os/kernel: 4.15.0-136-generic (x86_64)
- os/type: linux
- os/arch: amd64
- go/version: go1.16
- go/linking: static
- go/tags: none
```

Note: before rclone version 1.55 the os/type and os/arch lines were merged, and the "go/version" line was tagged as "go version".

If you supply the --check flag, then it will do an online check to compare your version with the latest release and the latest beta.

```
$ rclone version --check
yours:  1.42.0.6
latest: 1.42          (released 2018-06-16)
beta:   1.42.0.5      (released 2018-06-17)
```

Or

```
$ rclone version --check
yours:  1.41
latest: 1.42          (released 2018-06-16)
  upgrade: https://downloads.rclone.org/v1.42
beta:   1.42.0.5      (released 2018-06-17)
  upgrade: https://beta.rclone.org/v1.42-005-g56e1e820
```

If you supply the --deps flag then rclone will print a list of all the packages it depends on and their versions along with some other information about the build.

```
rclone version [flags]
```

## Options

```
      --check   Check for new version
      --deps    Show the Go dependencies
  -h, --help    help for version
```

See the [global flags page](https://rclone.org/flags/)  for global options not listed here.

## See Also

- [rclone](https://rclone.org/commands/rclone/)  - Show help for rclone commands, flags and backends.

 Contents 

Platinum Sponso⁠r

[https://internxt.com/specialoffer/rclone](https://internxt.com/specialoffer/rclone)

Gold Sponso⁠r

[https://www.idrive.com/e2/?refer=rclone](https://www.idrive.com/e2/?refer=rclone)

Gold Sponso⁠r

[https://files.com/?utm_source=rclone&utm_medium=referral&utm_campaign=banner&utm_term=rclone](https://files.com/?utm_source=rclone&utm_medium=referral&utm_campaign=banner&utm_term=rclone)

 Share and Enjoy 

[Twitter](https://twitter.com/intent/tweet/?text=rclone%20-%20rsync%20for%20cloud%20storage%20from%20%40njcw&url=https%3A%2F%2Frclone.org)
[Facebook](https://facebook.com/sharer/sharer.php?u=https%3A%2F%2Frclone.org)
[Reddit](https://reddit.com/submit/?url=https%3A%2F%2Frclone.org&resubmit=true&title=rclone%20-%20rsync%20for%20cloud%20storage)

 Links 

[Rclone forum](https://forum.rclone.org)
[GitHub project](https://github.com/rclone/rclone)
[Rclone Wiki](https://github.com/rclone/rclone/wiki)
[Sponsor](https://rclone.org/sponsor/)
[@njcw](https://twitter.com/njcw)
