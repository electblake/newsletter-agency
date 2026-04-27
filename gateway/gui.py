from __future__ import annotations

import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

    try:
        from PySide6.QtCore import QThread, Signal
        from PySide6.QtGui import QFont
        from PySide6.QtWidgets import (
            QApplication,
            QDialog,
            QFormLayout,
            QHBoxLayout,
            QLabel,
            QLineEdit,
            QMessageBox,
            QPushButton,
            QFileDialog,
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

    # Ensure this path is a repository.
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
    DARK_THEME_STYLESHEET = """
    QWidget {
        background-color: #0f172a;
        color: #e5e7eb;
        font-family: "Segoe UI", "Inter", "Arial", sans-serif;
        font-size: 12px;
    }

    QLineEdit {
        background-color: #111827;
        border: 1px solid #334155;
        border-radius: 4px;
        padding: 6px;
        color: #f1f5f9;
    }

    QPushButton {
        background-color: #1d4ed8;
        border: 1px solid #1e40af;
        border-radius: 4px;
        padding: 8px 12px;
        color: #f8fafc;
    }

    QPushButton:disabled {
        background-color: #334155;
        border-color: #475569;
        color: #94a3b8;
    }

    QLabel#statusLabel {
        border: 1px solid #334155;
        border-radius: 4px;
        padding: 10px;
        background-color: #111827;
    }
    """

    def __init__(self) -> None:
        super().__init__()
        self.repo_root = Path(__file__).resolve().parents[1]

        self.setWindowTitle("Newsletter Gateway Launcher")
        self.setModal(True)
        self.setMinimumWidth(560)
        self.setStyleSheet(self.DARK_THEME_STYLESHEET)

        self._build_ui()
        self._begin_update_check()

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

        form.addRow("Host", self.host_edit)
        form.addRow("Port", self.port_edit)
        form.addRow("Registry", self._registry_input_row())
        layout.addLayout(form)

        self.status_label = QLabel("Checking remote updates...")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(False)
        layout.addWidget(self.status_label)

        self.start_button = QPushButton("Launch Server")
        self.update_button = QPushButton("Update")
        self.close_button = QPushButton("Close")

        self.start_button.clicked.connect(self._start_server)
        self.update_button.clicked.connect(self._update_unwired)
        self.close_button.clicked.connect(self.close)

        button_row = QHBoxLayout()
        button_row.addWidget(self.start_button)
        button_row.addWidget(self.update_button)
        button_row.addWidget(self.close_button)
        layout.addLayout(button_row)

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

    def _start_server(self) -> None:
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

        if os.name == "nt":
            ps_command = subprocess.list2cmdline([str(part) for part in command])
            cwd_arg = subprocess.list2cmdline([str(self.repo_root)])
            subprocess.Popen(
                [
                    "powershell",
                    "-NoExit",
                    "-Command",
                    f'Set-Location {cwd_arg}; {ps_command}',
                ],
                creationflags=subprocess.CREATE_NEW_CONSOLE,
                cwd=str(self.repo_root),
                env=os.environ.copy(),
            )
        else:
            subprocess.Popen(
                command,
                cwd=str(self.repo_root),
                start_new_session=True,
                close_fds=True,
                env=os.environ.copy(),
            )

        self.start_button.setEnabled(False)
        self.status_label.setText(f"Server launch requested at {host}:{port} using {registry}")

    def _update_unwired(self) -> None:
        QMessageBox.information(self, "Update", "Update action is not wired yet.")


def main() -> None:
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    dialog = GatewayLauncherDialog()
    dialog.show()
    raise SystemExit(app.exec())


if __name__ == "__main__":
    main()
