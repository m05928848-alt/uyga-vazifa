from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt

class JuftSonlar(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Juft sonlarni chiqarish")

        self.input = QLineEdit()
        self.btn = QPushButton("Juft sonlarni chiqarish")
        self.display = QLabel()
        self.display.setAlignment(Qt.AlignCenter)

        vbox = QVBoxLayout(self)
        vbox.addWidget(self.input)
        vbox.addWidget(self.btn)
        vbox.addWidget(self.display)

        self.btn.clicked.connect(self.show_even)

    def show_even(self):
        sonlar = self.input.text().split()
        juftlar = [son for son in sonlar if int(son) % 2 == 0]
        self.display.setText(" ".join(juftlar))

app = QApplication([])
win = JuftSonlar()
win.show()
app.exec_()