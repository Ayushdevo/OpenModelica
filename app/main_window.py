from __future__ import annotations

from pathlib import Path
from typing import Optional

from PyQt6.QtCore import QThread
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import (
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QSpinBox,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from app.constants import (
    APP_NAME,
    DEFAULT_EXECUTABLE,
    MODEL_DIR,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from app.dialogs import AppDialogs
from app.logger import SimulationLogger
from app.style import apply_theme
from app.validator import InputValidator
from app.worker import SimulationWorker


class MainWindow(QMainWindow):
    """Primary application window for launching OpenModelica simulations."""

    def __init__(self) -> None:
        super().__init__()
        self.thread: Optional[QThread] = None
        self.worker: Optional[SimulationWorker] = None
        self.setWindowTitle(APP_NAME)
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self._build_ui()
        self._auto_detect_executable()

    def _build_ui(self) -> None:
        apply_theme(self)

        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        title_label = QLabel(APP_NAME)
        title_label.setStyleSheet("font-size: 24px; font-weight: 700; padding-bottom: 4px;")
        layout.addWidget(title_label)

        form_layout = QFormLayout()
        form_layout.setSpacing(12)

        executable_row = QHBoxLayout()
        self.executable_edit = QLineEdit()
        self.executable_edit.setPlaceholderText("Select compiled executable (.exe or .bat)")
        if DEFAULT_EXECUTABLE.exists():
            self.executable_edit.setText(str(DEFAULT_EXECUTABLE))

        browse_button = QPushButton("Browse")
        browse_button.clicked.connect(self.browse_executable)

        executable_row.addWidget(self.executable_edit, 1)
        executable_row.addWidget(browse_button)
        form_layout.addRow("Executable:", executable_row)

        self.start_spin = QSpinBox()
        self.start_spin.setRange(0, 4)
        self.start_spin.setValue(0)
        form_layout.addRow("Start Time:", self.start_spin)

        self.stop_spin = QSpinBox()
        self.stop_spin.setRange(1, 4)
        self.stop_spin.setValue(1)
        form_layout.addRow("Stop Time:", self.stop_spin)

        layout.addLayout(form_layout)

        self.run_button = QPushButton("Run Simulation")
        self.run_button.setMinimumHeight(44)
        self.run_button.clicked.connect(self.run_simulation)
        layout.addWidget(self.run_button)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        layout.addWidget(self.progress_bar)

        self.console = QPlainTextEdit()
        self.console.setReadOnly(True)
        self.console.setPlaceholderText("Simulation output will appear here...")
        layout.addWidget(self.console, 1)

        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

        self._create_menu_bar()

    def _create_menu_bar(self) -> None:
        file_menu = self.menuBar().addMenu("&File")
        exit_action = QAction("&Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        help_menu = self.menuBar().addMenu("&Help")
        about_action = QAction("&About", self)
        about_action.triggered.connect(lambda: AppDialogs.show_about(self))
        help_menu.addAction(about_action)

    def _auto_detect_executable(self) -> None:
        if self.executable_edit.text().strip():
            return

        # Prefer a single .bat when available (it usually sets required PATH)
        exes = sorted(p for p in MODEL_DIR.glob("*.exe") if p.is_file())
        bats = sorted(p for p in MODEL_DIR.glob("*.bat") if p.is_file())

        chosen: Optional[Path] = None
        if len(bats) >= 1:
            # Prefer the first .bat if any are present
            chosen = bats[0]
        elif len(exes) == 1:
            chosen = exes[0]

        if chosen:
            self.executable_edit.setText(str(chosen))
            self.status_bar.showMessage("Auto-detected executable from compiled_model")

    def browse_executable(self) -> None:
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Select Executable",
            str(MODEL_DIR),
            "Executable Files (*.exe *.bat)",
        )

        if file_name:
            self.executable_edit.setText(file_name)

    def _recommend_bat_if_exists(self, executable: str) -> None:
        """If the user selected an .exe that has a .bat sibling, recommend using the .bat."""
        exe_path = Path(executable)
        if exe_path.suffix.lower() == ".exe":
            bat_sibling = exe_path.with_suffix(".bat")
            if bat_sibling.exists():
                AppDialogs.show_info(
                    self,
                    "Recommendation",
                    f"A companion batch file was found: {bat_sibling.name}.\nUsing it ensures required OpenModelica DLLs are available.",
                )

    def _append_output(self, text: str) -> None:
        self.console.appendPlainText(text)

    def _set_running_state(self, running: bool) -> None:
        self.run_button.setEnabled(not running)
        self.progress_bar.setRange(0, 0 if running else 100)
        self.progress_bar.setValue(0 if running else 100)

    def run_simulation(self) -> None:
        executable = self.executable_edit.text().strip()
        # If user selected a .exe but a companion .bat exists, prefer the .bat
        if executable:
            try:
                exe_path = Path(executable)
                if exe_path.suffix.lower() == ".exe":
                    bat_sibling = exe_path.with_suffix(".bat")
                    if bat_sibling.exists():
                        executable = str(bat_sibling)
                        self.executable_edit.setText(executable)
                        self._append_output(
                            f"Found companion batch file; switching to: {bat_sibling.name}"
                        )
                        self.status_bar.showMessage("Using companion .bat to ensure runtime DLLs are available")
            except Exception:
                # non-fatal, continue with original executable
                pass
        start_value = self.start_spin.value()
        stop_value = self.stop_spin.value()

        valid, message = InputValidator.validate(executable, start_value, stop_value)
        if not valid:
            AppDialogs.show_warning(self, "Validation Error", message)
            return

        self.console.clear()
        self._set_running_state(True)
        self.status_bar.showMessage("Running simulation...")
        self._append_output("=" * 60)
        self._append_output("Simulation Started")
        self._append_output("=" * 60)
        self._append_output(f"Executable : {executable}")
        self._append_output(f"Start Time : {start_value}")
        self._append_output(f"Stop Time  : {stop_value}")
        self._append_output("")

        self.thread = QThread(self)
        self.worker = SimulationWorker(
            executable=executable,
            start=start_value,
            stop=stop_value,
            logger=SimulationLogger(),
        )
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.started.connect(lambda: None)
        self.worker.finished.connect(self._on_finished)
        self.worker.success.connect(self._handle_success)
        self.worker.error.connect(self._handle_error)
        self.worker.output.connect(self._append_output)
        self.worker.progress.connect(self._update_progress)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        self.thread.start()

    def _on_finished(self, result: object) -> None:
        self._set_running_state(False)
        if self.thread is not None:
            self.thread = None
        if self.worker is not None:
            self.worker = None

    def _update_progress(self, value: int) -> None:
        if value < 0:
            self.progress_bar.setRange(0, 0)
            self.progress_bar.setValue(0)
        else:
            self.progress_bar.setRange(0, 100)
            self.progress_bar.setValue(value)

    def _handle_success(self, result: object) -> None:
        self.status_bar.showMessage("Simulation completed successfully.")
        AppDialogs.show_info(
            self,
            "Success",
            "Simulation completed successfully.",
        )

    def _handle_error(self, message: str) -> None:
        self.status_bar.showMessage("Simulation finished with errors.")
        AppDialogs.show_error(self, "Simulation Error", message)

    def closeEvent(self, event) -> None:
        if self.thread is not None and self.thread.isRunning():
            self.thread.requestInterruption()
            self.thread.quit()
        super().closeEvent(event)