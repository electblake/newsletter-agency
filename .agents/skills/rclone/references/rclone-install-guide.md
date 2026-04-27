# Rclone Install And Verification Guide

Sources: official rclone install docs at `https://rclone.org/install/`, mirrored at `.agents/references/rclone/2026-04-26/rclone.org/install/index.md`, plus project preference for `mise`.

## Project-Preferred Install: mise

When `mise` is available, prefer this project-local simple install path:

```powershell
mise use rclone
rclone version
```

For a global mise-managed install without changing the current project config:

```powershell
mise install rclone
rclone version
```

After install, verify safe rclone state:

```powershell
rclone config file
rclone listremotes
```

If `mise` is not installed or not appropriate for the environment, use one of the official methods below.

## Action: Check If Rclone Is Installed

Run:

```powershell
rclone version
```

If that succeeds, also inspect config state without exposing secrets:

```powershell
rclone config file
rclone listremotes
```

Interpretation:

- `rclone version` succeeds: rclone executable is installed and on `PATH`.
- `rclone config file` prints the config path. Do not print config contents.
- `rclone listremotes` lists configured remote names only.
- Command not found: rclone is missing or not on `PATH`; install before using rclone workflows.

On Windows, if `rclone.exe` was downloaded as a portable binary but is not on `PATH`, run it by full path or add its folder to `PATH`.

## Action: Recommended Linux/macOS/BSD Script Install

Official install script:

```bash
sudo -v ; curl https://rclone.org/install.sh | sudo bash
```

Beta install:

```bash
sudo -v ; curl https://rclone.org/install.sh | sudo bash -s beta
```

The official page notes the script checks the installed version first and does not re-download if not needed.

After install:

```bash
rclone version
rclone config
```

## Action: Linux Precompiled Binary Install

Official binary pattern for linux amd64:

```bash
curl -O https://downloads.rclone.org/rclone-current-linux-amd64.zip
unzip rclone-current-linux-amd64.zip
cd rclone-*-linux-amd64
sudo cp rclone /usr/bin/
sudo chown root:root /usr/bin/rclone
sudo chmod 755 /usr/bin/rclone
sudo mkdir -p /usr/local/share/man/man1
sudo cp rclone.1 /usr/local/share/man/man1/
sudo mandb
rclone version
rclone config
```

Use the correct binary archive for the host architecture when not linux amd64.

## Action: macOS Install

Homebrew:

```bash
brew install rclone
rclone version
```

Official docs note the Homebrew version may not support `mount` anymore and third-party package manager versions may be out of date. If `mount` matters, prefer the official precompiled binary or source build with the needed mount support.

MacPorts:

```bash
sudo port install rclone
rclone version
```

Official precompiled binary using curl:

```bash
cd
curl -O https://downloads.rclone.org/rclone-current-osx-amd64.zip
unzip -a rclone-current-osx-amd64.zip
cd rclone-*-osx-amd64
sudo mkdir -p /usr/local/bin
sudo mv rclone /usr/local/bin/
rclone version
rclone config
```

If downloaded with a web browser and blocked by Gatekeeper, the official page gives:

```bash
xattr -d com.apple.quarantine rclone
```

## Action: Windows Install

Recommended simple options:

```powershell
winget install Rclone.Rclone
rclone version
```

Chocolatey:

```powershell
choco search rclone
choco install rclone
rclone version
```

Scoop:

```powershell
scoop install rclone
rclone version
```

Manual portable install:

1. Download the correct Windows archive from `https://rclone.org/downloads/`.
2. Extract `rclone.exe`.
3. Put it in a stable folder.
4. Add that folder to `PATH` or call `rclone.exe` by full path.
5. Run:

```powershell
rclone.exe version
rclone.exe config
```

If using `rclone mount`, the official Windows docs say WinFsp is also needed.

## Action: Docker Install/Use

Official rclone image:

```bash
docker pull rclone/rclone:latest
docker run --rm rclone/rclone:latest version
```

For real workflows, mount both the host rclone config directory and data directory. The official docs emphasize mounting the whole config directory, not only `rclone.conf`, because rclone updates tokens and may rename the file.

Example:

```bash
docker run --rm \
  --volume ~/.config/rclone:/config/rclone \
  --volume ~/data:/data \
  --user $(id -u):$(id -g) \
  rclone/rclone \
  listremotes
```

## Action: Snap Install

```bash
sudo snap install rclone
rclone version
```

Official docs note snap strict confinement changes the default config directory to `/home/$USER/snap/rclone/current/.config/rclone` and `rclone mount` is not supported by the snap package.

## Action: Source Install

Official docs require Go 1.24 or newer.

```bash
git clone https://github.com/rclone/rclone.git
cd rclone
go build
./rclone version
```

Go install:

```bash
go install github.com/rclone/rclone@latest
rclone version
```

For macOS/Windows mount support from source, official docs mention building with `-tags cmount`; this may require additional compiler/FUSE dependencies.

## Action: Update Existing Rclone

Official docs say an already installed rclone can be updated with:

```powershell
rclone selfupdate
rclone version
```

Use package-manager update commands instead when rclone was installed by a package manager and the environment expects package-managed updates.

## Notes For Agents

- Prefer `mise use rclone` or `mise install rclone` in this project when `mise` is available.
- Prefer official script or precompiled binary methods when the user wants the current upstream rclone and is not using `mise`.
- Package-manager installs are convenient but the official docs warn distro/package versions may be out of date or third-party maintained.
- Do not run install commands requiring admin rights without telling the user what will be changed.
- After install, always verify with `rclone version`.
- Do not run `rclone config show`; use `rclone config file` and `rclone listremotes` unless the user explicitly asks for config contents and secrets can be redacted.
