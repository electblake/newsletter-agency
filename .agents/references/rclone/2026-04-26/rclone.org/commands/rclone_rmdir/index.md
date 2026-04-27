<!--
source: https://rclone.org/commands/rclone_rmdir/
retrieved: 2026-04-26T21:16:22.186293+00:00
final_url: https://rclone.org/commands/rclone_rmdir/
content_type: text/html
-->

# rclone rmdir

Remove the empty directory at path.

## Synopsis

This removes empty directory given by path. Will not remove the path if it has any objects in it, not even empty subdirectories. Use command [rmdirs](https://rclone.org/commands/rclone_rmdirs/)  (or [delete](https://rclone.org/commands/rclone_delete/)  with option `--rmdirs`) to do that.

To delete a path and any objects in it, use [purge](https://rclone.org/commands/rclone_purge/)  command.

```
rclone rmdir remote:path [flags]
```

## Options

```
  -h, --help   help for rmdir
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
