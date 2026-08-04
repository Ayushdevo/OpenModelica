from __future__ import annotations

from PyQt6.QtWidgets import QWidget


def get_stylesheet() -> str:
    """Return the application-wide visual stylesheet."""
    return """
    QWidget {
        background-color: #f5f7fb;
        color: #1f2937;
        font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
        font-size: 12px;
    }

    QMainWindow {
        background-color: #f5f7fb;
    }

    QLabel {
        color: #1f2937;
    }

    QLineEdit, QSpinBox, QPlainTextEdit {
        border: 1px solid #cbd5e1;
        border-radius: 8px;
        padding: 8px 10px;
        background-color: white;
    }

    QLineEdit:focus, QSpinBox:focus, QPlainTextEdit:focus {
        border: 1px solid #2563eb;
    }

    QPushButton {
        background-color: #2563eb;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 16px;
        font-weight: 600;
    }

    QPushButton:hover {
        background-color: #1d4ed8;
    }

    QPushButton:disabled {
        background-color: #93c5fd;
        color: #eff6ff;
    }

    QProgressBar {
        border: 1px solid #cbd5e1;
        border-radius: 8px;
        text-align: center;
        background-color: #e2e8f0;
    }

    QProgressBar::chunk {
        background-color: #2563eb;
        border-radius: 8px;
    }

    QPlainTextEdit {
        background-color: #0f172a;
        color: #86efac;
        font-family: "Consolas", "Courier New", monospace;
        border-radius: 10px;
        padding: 10px;
    }

    QStatusBar {
        background-color: #f8fafc;
        color: #475569;
        padding: 4px 10px;
    }

    QMenuBar {
        background-color: #ffffff;
        padding: 4px;
    }

    QMenuBar::item:selected {
        background-color: #dbeafe;
        color: #1d4ed8;
    }
    """


def apply_theme(widget: QWidget) -> None:
    """Apply the shared style sheet to a widget."""
    widget.setStyleSheet(get_stylesheet())
