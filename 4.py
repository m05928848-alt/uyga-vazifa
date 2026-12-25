from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QGridLayout

class Kalkulyator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("python")

        self.display = QLineEdit()

        hbox = QHBoxLayout()
        for matn in ["Back", "CE", "C"]:
            btn = QPushButton(matn)
            btn.setStyleSheet("color: red")
            hbox.addWidget(btn)

        grid = QGridLayout()
        qatorlar = [
            ["7", "8", "9", "/", "√"],
            ["4", "5", "6", "*", "x²"],
            ["1", "2", "3", "-", "="],
            ["0", "+/-", ".", "+"]
        ]

        for i, qator in enumerate(qatorlar):
            for j, matn in enumerate(qator):
                btn = QPushButton(matn)
                btn.setFixedSize(36, 30)

                if matn.isdigit():
                    btn.setStyleSheet("color: blue")
                elif matn in ["/", "*", "-", "+", "="]:
                    btn.setStyleSheet("color: red")

                if matn == "=":
                    btn.setFixedSize(36, 66)
                    grid.addWidget(btn, i, j, 2, 1)
                else:
                    grid.addWidget(btn, i, j)

        vbox = QVBoxLayout(self)
        vbox.addWidget(self.display)
        vbox.addLayout(hbox)
        vbox.addLayout(grid)

app = QApplication([])
win = Kalkulyator()
win.show()
app.exec_()