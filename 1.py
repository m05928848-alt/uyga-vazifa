from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt

class Kvadrat(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kvadrat chizish")

        self.input = QLineEdit()
        self.btn = QPushButton("Chizish")
        self.display = QLabel()
        self.display.setAlignment(Qt.AlignCenter)

        vbox = QVBoxLayout(self)
        vbox.addWidget(self.input)
        vbox.addWidget(self.btn)
        vbox.addWidget(self.display)

        self.btn.clicked.connect(self.draw)

    def draw(self):
        n = int(self.input.text())
        row = " ".join("*" * n)
        self.display.setText("\n".join([row] * n))

app = QApplication([])
win = Kvadrat()
win.show()
app.exec_()