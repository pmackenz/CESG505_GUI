import sys

from ApplicationWindow import *

from PyQt6.QtWidgets import QApplication




def main():
    # Check whether there is already a running QApplication (e.g., if running
    # from an IDE).

    qapp = QApplication(sys.argv)

    app = ApplicationWindow()
    app.show()
    app.activateWindow()
    app.raise_()
    qapp.exec()
    sys.exit(qapp.exec())


if __name__ == "__main__":
    main()


