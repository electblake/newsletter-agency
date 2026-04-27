<!--
source: https://rclone.org/commands/rclone_about/
retrieved: 2026-04-26T21:16:16.568213+00:00
final_url: https://rclone.org/commands/rclone_about/
content_type: text/html
-->

# rclone about

added in v1.41

# rclone about

Get quota information from the remote.

## Synopsis

Prints quota information about a remote to standard output. The output is typically used, free, quota and trash contents.

E.g. Typical output from `rclone about remote:` is:

```
Total:   17 GiB
Used:    7.444 GiB
Free:    1.315 GiB
Trashed: 100.000 MiB
Other:   8.241 GiB
```

Where the fields are:

- Total: Total size available.

- Used: Total size used.

- Free: Total space available to this user.

- Trashed: Total space used by trash.

- Other: Total amount in other storage (e.g. Gmail, Google Photos).

- Objects: Total number of objects in the storage.

All sizes are in number of bytes.

Applying a `--full` flag to the command prints the bytes in full, e.g.

```
Total:   18253611008
Used:    7993453766
Free:    1411001220
Trashed: 104857602
Other:   8849156022
```

A `--json` flag generates conveniently machine-readable output, e.g.

```
{
  "total": 18253611008,
  "used": 7993453766,
  "trashed": 104857602,
  "other": 8849156022,
  "free": 1411001220
}
```

Not all backends print all fields. Information is not included if it is not provided by a backend. Where the value is unlimited it is omitted.

Some backends does not support the `rclone about` command at all, see complete list in [documentation](https://rclone.org/overview/#optional-features) .

```
rclone about remote: [flags]
```

## Options

```
      --full   Full numbers instead of human-readable
  -h, --help   help for about
      --json   Format output as JSON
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
