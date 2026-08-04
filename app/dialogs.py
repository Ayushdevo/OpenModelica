from __future__ import annotations

from typing import Optional

from PyQt6.QtWidgets import QMessageBox, QWidget


class AppDialogs:
    """Convenience wrappers for common dialog messages."""

    @staticmethod
    def show_warning(parent: Optional[QWidget], title: str, message: str) -> None:
        QMessageBox.warning(parent, title, message)

    @staticmethod
    def show_error(parent: Optional[QWidget], title: str, message: str) -> None:
        QMessageBox.critical(parent, title, message)

    @staticmethod
    def show_info(parent: Optional[QWidget], title: str, message: str) -> None:
        QMessageBox.information(parent, title, message)

    @staticmethod
    def show_about(parent: Optional[QWidget]) -> None:
        message = (
            "OpenModelica Desktop Runner\n\n"
            "Created for FOSSEE Semester Internship\n\n"
            "Python + PyQt6"
        )
        QMessageBox.about(parent, "About OpenModelica Desktop Runner", message)
