from PySide6.QtWidgets import QMainWindow
from view import Ui_MainWindow
from model import NameModel


class Controller(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.model = NameModel()

        # connect buttons
        self.ui.buttonCapitalize.clicked.connect(self.capitalize_text)
        self.ui.buttonReverse.clicked.connect(self.reverse_text)

    def capitalize_text(self):
        text = self.ui.lineEditInput.text()
        self.ui.labelResult.setText(self.model.capitalize(text))

    def reverse_text(self):
        text = self.ui.lineEditInput.text()
        self.ui.labelResult.setText(self.model.reverse(text))