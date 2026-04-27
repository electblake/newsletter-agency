<!--
source: https://rclone.org/commands/rclone_rmdirs/
retrieved: 2026-04-26T21:16:22.744692+00:00
final_url: https://rclone.org/commands/rclone_rmdirs/
content_type: text/html
-->

# rclone rmdirs

added in v1.35

# rclone rmdirs

Remove empty directories under the path.

## Synopsis

This recursively removes any empty directories (including directories that only contain empty directories), that it finds under the path. The root path itself will also be removed if it is empty, unless you supply the `--leave-root` flag.

Use command [rmdir](https://rclone.org/commands/rclone_rmdir/)  to delete just the empty directory given by path, not recurse.

This is useful for tidying up remotes that rclone has left a lot of empty directories in. For example the [delete](https://rclone.org/commands/rclone_delete/)  command will delete files but leave the directory structure (unless used with option `--rmdirs`).

This will delete `--checkers` directories concurrently so if you have thousands of empty directories consider increasing this number.

To delete a path and any objects in it, use the [purge](https://rclone.org/commands/rclone_purge/)  command.

```
rclone rmdirs remote:path [flags]
```

## Options

```
  -h, --help         help for rmdirs
      --leave-root   Do not remove root directory if empty
```

Options shared with other commands are described next. See the [global flags page](https://rclone.org/flags/)  for global options not listed here.

### Important Options

Important flags useful for most commands

```
  -n, --dry-run         Do a trial run with no permanent changes
  -i, --interactive     Enable interactive mode
  -v, --verbose count   Print lots more stuff (repeat for more)
```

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
