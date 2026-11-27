
import sys

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from gui.interface import AmirWindow


def main():

    app = QApplication(sys.argv)

    app.setApplicationName("Amir AI")
    app.setLayoutDirection(
        Qt.LayoutDirection.RightToLeft
    )

    window = AmirWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
