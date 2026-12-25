from PyQt5.QtWidgets import QApplication, QWidget, QTextEdit, QPushButton, QLabel, QVBoxLayout

class MatnTahlil(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Matn tahlil dasturi")

        self.input = QTextEdit()
        self.display = QLabel()
        self.btn = QPushButton("Hisobla")

        vbox = QVBoxLayout(self)
        vbox.addWidget(self.input)
        vbox.addWidget(self.display)
        vbox.addWidget(self.btn)

        self.btn.clicked.connect(self.count)

    def count(self):
        matn = self.input.toPlainText()
        sozlar = len(matn.split())
        harflar = sum(belgi.isalpha() for belgi in matn)
        belgilar = len(matn)
        self.display.setText(
            f"So'zlar soni: {sozlar}\nHarflar soni: {harflar}\nBelgilar soni: {belgilar}"
        )

app = QApplication([])
win = MatnTahlil()
win.show()
app.exec_()