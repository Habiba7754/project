from PyQt5.QtWidgets import *
from bir import GameWindow

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.v_main_lay = QVBoxLayout()

        self.info = QListWidget()
        self.info.addItem("1 dan 100 gacha random son o'ylangan")
        self.info.addItem("Siz uni topishingiz kerak")
        self.info.addItem("Urinish sonini tanlang")
        self.info.addItem("O'yinni boshlash uchun Start tugmasini bosing")

        self.r1 = QRadioButton("3 ta urinish")
        self.r2 = QRadioButton("5 ta urinish")
        self.r3 = QRadioButton("10 ta urinish")
        self.r2.setChecked(True)
        
        self.btn_start = QPushButton("Start")
        self.btn_start.clicked.connect(self.start_game)

        self.v_main_lay.addWidget(self.info)
        self.v_main_lay.addWidget(self.r1)
        self.v_main_lay.addWidget(self.r2)
        self.v_main_lay.addWidget(self.r3)
        self.v_main_lay.addWidget(self.btn_start)

        self.setLayout(self.v_main_lay)

    def start_game(self):
        if self.r1.isChecked():
            attempts = 3
        elif self.r2.isChecked():
            attempts = 5
        else:
            attempts = 10

        self.game = GameWindow(attempts, self.show_menu)
        self.game.show()
        self.hide()

    def show_menu(self):
        self.show()


app = QApplication([])
win = MyWindow()
win.show()
app.exec_()