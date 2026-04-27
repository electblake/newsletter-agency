<!--
source: https://rclone.org/commands/rclone_serve/
retrieved: 2026-04-26T21:16:28.642141+00:00
final_url: https://rclone.org/commands/rclone_serve/
content_type: text/html
-->

# rclone serve

added in v1.39

# rclone serve

Serve a remote over a protocol.

## Synopsis

Serve a remote over a given protocol. Requires the use of a subcommand to specify the protocol, e.g.

```
rclone serve http remote:
```

When the "--metadata" flag is enabled, the following metadata fields will be provided as headers:

- "content-disposition"

- "cache-control"

- "content-language"

- "content-encoding" Note: The availability of these fields depends on whether the remote supports metadata.

Each subcommand has its own options which you can see in their help.

```
rclone serve <protocol> [opts] <remote> [flags]
```

## Options

```
  -h, --help   help for serve
```

See the [global flags page](https://rclone.org/flags/)  for global options not listed here.

## See Also

- [rclone](https://rclone.org/commands/rclone/)  - Show help for rclone commands, flags and backends.

- [rclone serve dlna](https://rclone.org/commands/rclone_serve_dlna/)  - Serve remote:path over DLNA

- [rclone serve docker](https://rclone.org/commands/rclone_serve_docker/)  - Serve any remote on docker's volume plugin API.

- [rclone serve ftp](https://rclone.org/commands/rclone_serve_ftp/)  - Serve remote:path over FTP.

- [rclone serve http](https://rclone.org/commands/rclone_serve_http/)  - Serve the remote over HTTP.

- [rclone serve nfs](https://rclone.org/commands/rclone_serve_nfs/)  - Serve the remote as an NFS mount

- [rclone serve restic](https://rclone.org/commands/rclone_serve_restic/)  - Serve the remote for restic's REST API.

- [rclone serve s3](https://rclone.org/commands/rclone_serve_s3/)  - Serve remote:path over s3.

- [rclone serve sftp](https://rclone.org/commands/rclone_serve_sftp/)  - Serve the remote over SFTP.

- [rclone serve webdav](https://rclone.org/commands/rclone_serve_webdav/)  - Serve remote:path over WebDAV.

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
