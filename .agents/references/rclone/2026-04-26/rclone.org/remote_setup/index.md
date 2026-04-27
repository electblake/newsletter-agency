<!--
source: https://rclone.org/remote_setup/
retrieved: 2026-04-26T21:16:05.183237+00:00
final_url: https://rclone.org/remote_setup/
content_type: text/html
-->

# Configuring rclone on a remote / headless machine

Some of the configurations (those involving oauth2) require an internet-connected web browser.

If you are trying to set rclone up on a remote or headless machine with no browser available on it (e.g. a NAS or a server in a datacenter), then you will need to use an alternative means of configuration. There are three ways of doing it, described below.

## Configuring using rclone authorize

On the headless machine run [rclone config](https://rclone.org/commands/rclone_config) , but answer `N` to the question `Use web browser to automatically authenticate rclone with remote?`.

```
Use web browser to automatically authenticate rclone with remote?
 * Say Y if the machine running rclone has a web browser you can use
 * Say N if running rclone on a (remote) machine without web browser access
If not sure try Y. If Y failed, try N.

y) Yes (default)
n) No
y/n> n

Option config_token.
For this to work, you will need rclone available on a machine that has
a web browser available.
For more help and alternate methods see: https://rclone.org/remote_setup/
Execute the following on the machine with the web browser (same rclone
version recommended):
        rclone authorize "onedrive"
Then paste the result.
Enter a value.
config_token>
```

Then on your main desktop machine, run [rclone authorize](https://rclone.org/commands/rclone_authorize/) .

```
rclone authorize "onedrive"
NOTICE: Make sure your Redirect URL is set to "http://localhost:53682/" in your custom config.
NOTICE: If your browser doesn't open automatically go to the following link: http://127.0.0.1:53682/auth?state=xxxxxxxxxxxxxxxxxxxxxx
NOTICE: Log in and authorize rclone for access
NOTICE: Waiting for code...

Got code
Paste the following into your remote machine --->
SECRET_TOKEN
<---End paste
```

Then back to the headless machine, paste in the code.

```
config_token> SECRET_TOKEN
--------------------
[acd12]
client_id =
client_secret =
token = SECRET_TOKEN
--------------------
y) Yes this is OK
e) Edit this remote
d) Delete this remote
y/e/d>
```

## Configuring by copying the config file

Rclone stores all of its configuration in a single file. This can easily be copied to configure a remote rclone (although some backends does not support reusing the same configuration, consult your backend documentation to be sure).

Start by running [rclone config](https://rclone.org/commands/rclone_config)  to create the configuration file on your desktop machine.

```
rclone config
```

Then locate the file by running [rclone config file](https://rclone.org/commands/rclone_config_file) .

```
$ rclone config file
Configuration file is stored at:
/home/user/.rclone.conf
```

Finally, transfer the file to the remote machine (scp, cut paste, ftp, sftp, etc.) and place it in the correct location (use [rclone config file](https://rclone.org/commands/rclone_config_file)  on the remote machine to find out where).

## Configuring using SSH Tunnel

If you have an SSH client installed on your local machine, you can set up an SSH tunnel to redirect the port 53682 into the headless machine by using the following command:

```
ssh -L localhost:53682:localhost:53682 username@remote_server
```

Then on the headless machine run [rclone config](https://rclone.org/commands/rclone_config)  and answer `Y` to the question `Use web browser to automatically authenticate rclone with remote?`.

```
Use web browser to automatically authenticate rclone with remote?
 * Say Y if the machine running rclone has a web browser you can use
 * Say N if running rclone on a (remote) machine without web browser access
If not sure try Y. If Y failed, try N.

y) Yes (default)
n) No
y/n> y
NOTICE: Make sure your Redirect URL is set to "http://localhost:53682/" in your custom config.
NOTICE: If your browser doesn't open automatically go to the following link: http://127.0.0.1:53682/auth?state=xxxxxxxxxxxxxxxxxxxxxx
NOTICE: Log in and authorize rclone for access
NOTICE: Waiting for code...
```

Finally, copy and paste the presented URL `http://127.0.0.1:53682/auth?state=xxxxxxxxxxxxxxxxxxxxxx` to the browser on your local machine, complete the auth and you are done.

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
