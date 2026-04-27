from __future__ import annotations

import os
import shutil
import signal
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:
    from PySide6.QtCore import QTimer, QThread, Signal
    from PySide6.QtWidgets import (
        QApplication,
        QDialog,
        QFormLayout,
        QHBoxLayout,
        QGroupBox,
        QLabel,
        QLineEdit,
        QComboBox,
        QFileDialog,
        QMessageBox,
        QPushButton,
        QStyle,
        QVBoxLayout,
    )
except Exception as exc:  # pragma: no cover - explicit dependency boundary
    raise SystemExit(
        "Missing dependency: PySide6 is required to run the GUI launcher. "
        "Install it with: uv add PySide6"
    ) from exc


@dataclass
class LaunchSummary:
    status: str
    current: str
    remote: str


class UpdateChecker(QThread):
    finished = Signal(object)

    def __init__(self, repo_root: Path) -> None:
        super().__init__()
        self.repo_root = repo_root

    def run(self) -> None:
        self.finished.emit(_check_remote_updates(self.repo_root))


def _run_git(repo_root: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        check=False,
    )


def _check_remote_updates(repo_root: Path) -> LaunchSummary:
    if shutil.which("git") is None:
        return LaunchSummary(
            status="Missing git executable. Install Git and re-run to check for updates.",
            current="",
            remote="",
        )

    repo_check = _run_git(repo_root, ["rev-parse", "--is-inside-work-tree"])
    if repo_check.returncode != 0:
        return LaunchSummary(
            status="Current directory is not a git repository.",
            current="",
            remote="",
        )

    remotes = _run_git(repo_root, ["remote"]).stdout.splitlines()
    if not [line.strip() for line in remotes if line.strip()]:
        return LaunchSummary(
            status="No git remotes are configured.",
            current="",
            remote="",
        )

    fetch = _run_git(repo_root, ["fetch", "--all", "--prune"])
    if fetch.returncode != 0:
        return LaunchSummary(
            status=f"Git fetch failed: {fetch.stderr.strip() or 'unknown error'}",
            current="",
            remote="",
        )

    branch = _run_git(repo_root, ["rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip() or "main"
    upstream = _run_git(repo_root, ["rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"])
    if upstream.returncode != 0:
        return LaunchSummary(
            status="Current branch has no upstream configured.",
            current=branch,
            remote="",
        )

    remote_ref = upstream.stdout.strip()
    remote = _run_git(repo_root, ["rev-parse", remote_ref]).stdout.strip()
    local = _run_git(repo_root, ["rev-parse", "HEAD"]).stdout.strip()

    if not remote:
        return LaunchSummary(status="Remote commit could not be resolved.", current=local, remote="")

    ahead_remote = _run_git(repo_root, ["merge-base", "--is-ancestor", local, remote_ref])
    ahead_local = _run_git(repo_root, ["merge-base", "--is-ancestor", remote_ref, local])

    if ahead_remote.returncode == 0 and ahead_local.returncode != 0:
        status = "Updates are available on the remote branch."
    elif ahead_local.returncode == 0 and ahead_remote.returncode != 0:
        status = "Local branch is ahead of remote."
    elif ahead_local.returncode == 0 and ahead_remote.returncode == 0:
        status = "No remote updates available."
    else:
        status = "Local and remote branches have diverged."

    return LaunchSummary(status=status, current=local, remote=remote)


class GatewayLauncherDialog(QDialog):
    def __init__(self) -> None:
        super().__init__()
        self.repo_root = Path(__file__).resolve().parents[1]
        self._defaults = {
            "host": "127.0.0.1",
            "port": "8765",
            "registry": "gateway/registry.json",
        }
        self.server_process: Optional[subprocess.Popen[str]] = None
        self.tailscale_process: Optional[subprocess.Popen[str]] = None
        self.tailscale_active = False
        self.status_poll_timer = QTimer(self)
        self.status_poll_timer.setInterval(1000)
        self.status_poll_timer.timeout.connect(self._refresh_process_state)

        self.setWindowTitle("Newsletter Gateway Launcher")
        self.setModal(True)
        self.setMinimumWidth(560)

        self._build_ui()
        self._begin_update_check()
        self._refresh_process_state()
        self.status_poll_timer.start()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)

        form = QFormLayout()
        self.host_edit = QLineEdit("127.0.0.1")
        self.port_edit = QLineEdit("8765")
        self.registry_edit = QLineEdit("gateway/registry.json")
        self.registry_edit.setReadOnly(True)

        self.host_edit.setObjectName("monospace")
        self.port_edit.setObjectName("monospace")
        self.registry_edit.setObjectName("monospace")
        self.host_edit.textChanged.connect(self._update_tailscale_command_display)
        self.port_edit.textChanged.connect(self._update_tailscale_command_display)

        self.status_label = QLabel("Checking remote updates...")
        self.status_label.setWordWrap(False)
        layout.addWidget(self.status_label)

        self.start_button = QPushButton("Launch Server")
        self.stop_button = QPushButton("Stop Server")
        self.reset_button = QPushButton("Restore Defaults")
        self.update_button = QPushButton("Update")
        self.quit_button = QPushButton("Quit")

        self.start_button.clicked.connect(self._start_server)
        self.stop_button.clicked.connect(self._stop_server)
        self.reset_button.clicked.connect(self._reset_defaults)
        self.update_button.clicked.connect(self._update_unwired)
        self.quit_button.clicked.connect(self._quit_launcher)

        self.tailscale_mode = QComboBox()
        self.tailscale_mode.addItem("Serve", "serve")
        self.tailscale_mode.addItem("Funnel", "funnel")
        self.tailscale_mode.currentIndexChanged.connect(self._update_tailscale_command_display)

        self.tailscale_command = QLineEdit()
        self.tailscale_command.setReadOnly(True)
        self.tailscale_command.setObjectName("monospace")

        self.tailscale_start_button = QPushButton("Start Sharing")
        self.tailscale_stop_button = QPushButton("Stop Sharing")
        self.tailscale_start_button.clicked.connect(self._start_tailscale)
        self.tailscale_stop_button.clicked.connect(self._stop_tailscale)

        server_group = QGroupBox("Gateway")
        server_layout = QVBoxLayout()
        server_layout.addLayout(form)
        server_row = QHBoxLayout()
        server_row.addWidget(self.start_button)
        server_row.addWidget(self.stop_button)
        server_row.addWidget(self.reset_button)
        server_layout.addLayout(server_row)
        server_group.setLayout(server_layout)

        form.addRow("Host", self.host_edit)
        form.addRow("Port", self.port_edit)
        form.addRow("Registry", self._registry_input_row())

        project_group = QGroupBox("Project")
        project_row = QHBoxLayout()
        project_row.addWidget(self.update_button)
        project_row.addWidget(self.quit_button)
        project_group.setLayout(project_row)

        tailscale_group = QGroupBox("Share with Tailscale")
        tailscale_layout = QVBoxLayout()
        tailscale_form = QFormLayout()
        tailscale_form.addRow("Mode", self.tailscale_mode)
        tailscale_form.addRow("Command", self.tailscale_command)
        tailscale_layout.addLayout(tailscale_form)
        tailscale_row = QHBoxLayout()
        tailscale_row.addWidget(self.tailscale_start_button)
        tailscale_row.addWidget(self.tailscale_stop_button)
        tailscale_layout.addLayout(tailscale_row)
        tailscale_group.setLayout(tailscale_layout)

        layout.addWidget(server_group)
        layout.addWidget(tailscale_group)
        layout.addWidget(project_group)
        self._update_tailscale_command_display()

    def _registry_input_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        row.addWidget(self.registry_edit)

        browse = QPushButton()
        browse.setToolTip("Select registry file")
        browse.setIcon(self.style().standardIcon(QStyle.StandardPixmap.SP_DirOpenIcon))
        browse.clicked.connect(self._pick_registry_file)
        row.addWidget(browse)
        return row

    def _pick_registry_file(self) -> None:
        start_dir = str(self.repo_root / "gateway")
        selected, _ = QFileDialog.getOpenFileName(
            self,
            "Select Registry JSON file",
            start_dir,
            "JSON Files (*.json);;All Files (*.*)",
        )
        if selected:
            self.registry_edit.setText(selected)

    def _begin_update_check(self) -> None:
        self.update_worker = UpdateChecker(self.repo_root)
        self.update_worker.finished.connect(self._on_update_result)
        self.update_worker.start()

    def _on_update_result(self, result: LaunchSummary) -> None:
        status = result.status
        if result.current:
            status = f"{status} | Local: {result.current[:12]}"
        if result.remote:
            status = f"{status} | Remote: {result.remote[:12]}"
        self.status_label.setText(status)

    def _refresh_process_state(self) -> None:
        server_running = self.server_process is not None and self.server_process.poll() is None
        if not server_running:
            self.start_button.setEnabled(True)
            self.stop_button.setEnabled(False)
            self.tailscale_start_button.setEnabled(False)
            self.tailscale_stop_button.setEnabled(False)
            if self.tailscale_active:
                self._stop_tailscale(silent=True)

            if self.server_process is not None:
                code = self.server_process.poll()
                if code is not None:
                    self.server_process = None
                    self.status_label.setText(f"Server process exited (code={code}).")
            return

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.tailscale_start_button.setEnabled(not self.tailscale_active)
        self.tailscale_stop_button.setEnabled(self.tailscale_active)
        self.status_label.setText(f"Server running (PID {self.server_process.pid}).")

    def _tailscale_target(self) -> str:
        host = self.host_edit.text().strip() or self._defaults["host"]
        port = self.port_edit.text().strip() or self._defaults["port"]
        bind_host = host if host in {"127.0.0.1", "::1", "localhost"} else "127.0.0.1"
        return f"{bind_host}:{port}"

    def _tailscale_mode_value(self) -> str:
        mode = self.tailscale_mode.currentData()
        return str(mode) if isinstance(mode, str) else "serve"

    def _tailscale_command_args(self) -> list[str]:
        return ["tailscale", self._tailscale_mode_value(), "--bg", self._tailscale_target()]

    def _tailscale_stop_command_args(self) -> list[str]:
        return ["tailscale", self._tailscale_mode_value(), "--off"]

    def _update_tailscale_command_display(self) -> None:
        self.tailscale_command.setText(" ".join(self._tailscale_command_args()))

    def _start_tailscale(self) -> None:
        if self.server_process is None or self.server_process.poll() is not None:
            QMessageBox.information(self, "Tailscale", "Start Gateway first before sharing via Tailscale.")
            return

        if self.tailscale_active:
            QMessageBox.information(self, "Tailscale", "Tailscale sharing is already active.")
            return

        if shutil.which("tailscale") is None:
            QMessageBox.critical(self, "Tailscale", "Missing dependency: tailscale executable not found in PATH.")
            return

        command = self._tailscale_command_args()
        env = os.environ.copy()

        if os.name == "nt":
            ps_command = subprocess.list2cmdline([str(part) for part in command])
            self.tailscale_process = subprocess.Popen(
                [
                    "powershell",
                    "-NoExit",
                    "-Command",
                    ps_command,
                ],
                creationflags=subprocess.CREATE_NEW_CONSOLE | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
                cwd=str(self.repo_root),
                env=env,
            )
        else:
            self.tailscale_process = subprocess.Popen(
                command,
                cwd=str(self.repo_root),
                start_new_session=True,
                close_fds=True,
                env=env,
            )

        self.tailscale_active = True
        self.tailscale_start_button.setEnabled(False)
        self.tailscale_stop_button.setEnabled(True)
        self.status_label.setText(
            f"Tailscale {self._tailscale_mode_value()} started on {self._tailscale_target()}."
        )

    def _start_server(self) -> None:
        if self.server_process is not None and self.server_process.poll() is None:
            QMessageBox.information(self, "Gateway", "Server is already running.")
            return

        host = self.host_edit.text().strip() or "127.0.0.1"
        port = self.port_edit.text().strip() or "8765"
        registry = self.registry_edit.text().strip() or "gateway/registry.json"

        if shutil.which("uv") is None:
            QMessageBox.critical(self, "Gateway", "Missing dependency: uv executable not found in PATH.")
            return

        command = [
            "uv",
            "run",
            "python",
            "-m",
            "gateway.server",
            "--host",
            host,
            "--port",
            port,
            "--registry",
            registry,
        ]
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"

        if os.name == "nt":
            ps_command = subprocess.list2cmdline([str(part) for part in command])
            cwd_arg = subprocess.list2cmdline([str(self.repo_root)])
            self.server_process = subprocess.Popen(
                [
                    "powershell",
                    "-NoExit",
                    "-Command",
                    f"Set-Location {cwd_arg}; {ps_command}",
                ],
                creationflags=subprocess.CREATE_NEW_CONSOLE | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
                cwd=str(self.repo_root),
                env=env,
            )
        else:
            self.server_process = subprocess.Popen(
                command,
                cwd=str(self.repo_root),
                start_new_session=True,
                close_fds=True,
                env=env,
            )

        self._refresh_process_state()

    def _stop_server(self) -> None:
        if self.server_process is None or self.server_process.poll() is not None:
            self._refresh_process_state()
            return

        self.status_label.setText(f"Stop requested for process {self.server_process.pid}.")

        if os.name == "nt":
            try:
                self.server_process.send_signal(signal.CTRL_BREAK_EVENT)
            except Exception:
                pass
            try:
                subprocess.run(
                    ["taskkill", "/PID", str(self.server_process.pid), "/T", "/F"],
                    capture_output=True,
                    text=True,
                    check=False,
                )
            except Exception:
                self.server_process.terminate()
        else:
            try:
                self.server_process.send_signal(signal.SIGINT)
            except Exception:
                self.server_process.terminate()

        try:
            self.server_process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                try:
                    self.server_process.terminate()
                except Exception:
                    pass
            else:
                self.server_process.terminate()

        if os.name == "nt":
            try:
                subprocess.run(
                    ["taskkill", "/PID", str(self.server_process.pid), "/T", "/F"],
                    capture_output=True,
                    text=True,
                    check=False,
                )
            except Exception:
                pass

        if self.tailscale_active:
            self._stop_tailscale(silent=True)

        self._refresh_process_state()

    def _stop_tailscale(self, *, silent: bool = False) -> None:
        if self.tailscale_active and self.tailscale_process is not None:
            if os.name == "nt":
                try:
                    self.tailscale_process.send_signal(signal.CTRL_BREAK_EVENT)
                except Exception:
                    pass
            else:
                try:
                    self.tailscale_process.terminate()
                except Exception:
                    pass

            try:
                self.tailscale_process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                if os.name == "nt":
                    try:
                        self.tailscale_process.terminate()
                    except Exception:
                        pass
                else:
                    try:
                        self.tailscale_process.terminate()
                    except Exception:
                        pass

        if self.tailscale_active:
            off_args = self._tailscale_stop_command_args()
            try:
                subprocess.run(
                    off_args,
                    cwd=str(self.repo_root),
                    capture_output=True,
                    text=True,
                    check=False,
                )
            except Exception:
                if not silent:
                    QMessageBox.warning(self, "Tailscale", "Failed to run tailscale off command.")

        self.tailscale_process = None
        self.tailscale_active = False
        self.tailscale_start_button.setEnabled(self.server_process is not None and self.server_process.poll() is None)
        self.tailscale_stop_button.setEnabled(False)
        if not silent:
            self.status_label.setText("Tailscale sharing stopped.")

    def _update_unwired(self) -> None:
        QMessageBox.information(self, "Update", "Update action is not wired yet.")

    def _reset_defaults(self) -> None:
        self.host_edit.setText(self._defaults["host"])
        self.port_edit.setText(self._defaults["port"])
        self.registry_edit.setText(self._defaults["registry"])

    def _quit_launcher(self) -> None:
        if self.server_process is not None and self.server_process.poll() is None:
            response = QMessageBox(self)
            response.setIcon(QMessageBox.Icon.Question)
            response.setWindowTitle("Quit")
            response.setText("Server is running, would you like to Quit server as well?")
            always_button = response.addButton("Always", QMessageBox.ButtonRole.YesRole)
            yes_button = response.addButton("Yes", QMessageBox.ButtonRole.YesRole)
            no_button = response.addButton("No", QMessageBox.ButtonRole.NoRole)
            response.setDefaultButton(no_button)
            response.exec()
            selected = response.clickedButton()

            if selected is no_button:
                self.close()
                return

            if selected is yes_button or selected is always_button:
                if self.tailscale_active:
                    self._stop_tailscale()
                self._stop_server()
                self.close()
                return

            self.close()
            return

        self.close()


def main() -> None:
    app = QApplication(sys.argv)
    dialog = GatewayLauncherDialog()
    dialog.show()
    raise SystemExit(app.exec())


if __name__ == "__main__":
    main()
