

from PyQt6.QtWidgets import QWidget, QMainWindow, QVBoxLayout



from MainWidget import *

class ApplicationWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self._main = QWidget()
        self.setCentralWidget(MainWidget(self))

