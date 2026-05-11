import sys
from PySide6.QtWidgets import QApplication
from controller import Controller

app = QApplication(sys.argv)

window = Controller()
window.show()

sys.exit(app.exec())