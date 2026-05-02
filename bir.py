import random
from PyQt5.QtWidgets import *

class GameWindow(QWidget):
    def __init__(self, attempts, back_to_menu):
        super().__init__()

        self.back_to_menu = back_to_menu
        self.attempts_total = attempts

        self.v_main_lay = QVBoxLayout()
        self.h_lay = QHBoxLayout()

        self.lbl = QLabel()
        self.edit = QLineEdit()
        self.lbl_t = QLabel()

        self.btn_check = QPushButton("Check")
        self.btn_check.clicked.connect(self.check)

        self.btn_restart = QPushButton("Restart")
        self.btn_restart.clicked.connect(self.restart)

        self.btn_menu = QPushButton("Menu")   
        self.btn_menu.clicked.connect(self.menu)
       
        self.v_main_lay.addWidget(self.lbl)
        self.v_main_lay.addWidget(self.edit)
        self.v_main_lay.addWidget(self.btn_check)
        self.v_main_lay.addWidget(self.lbl_t)

        self.h_lay.addWidget(self.btn_menu)
        self.h_lay.addWidget(self.btn_restart)

        self.v_main_lay.addLayout(self.h_lay)

        self.setLayout(self.v_main_lay)

        self.start_new_game()

    def start_new_game(self):
        self.number = random.randint(1, 100)
        self.attempts = self.attempts_total
        self.game_over = False
        self.update_label()
        self.lbl_t.setText("")

    def update_label(self):
        self.lbl.setText(f"1-100 son toping  Qolgan: {self.attempts}")

    def check(self):
        if self.game_over:
            return
        
        guess = int(self.edit.text())
        self.attempts -= 1

        if guess < self.number:
            self.edit.clear()
            self.lbl_t.setText("Kattaroq son kiriting")
        elif guess > self.number:
            self.edit.clear()
            self.lbl_t.setText("Kichikroq son kiriting")
        else:
            self.edit.clear()
            self.lbl_t.setText("YUTDINGIZ 🎉")
            self.game_over = True

        self.lbl.setText(f"Qolgan urinish: {self.attempts}")

        if self.attempts == 0 and guess != self.number:
            self.lbl_t.setText(f"Yutqazdingiz  Son: {self.number}")
            self.game_over = True

            self.update_label()

    def restart(self):
        self.start_new_game()
        self.edit.clear()

    def menu(self):
        self.close()
        self.back_to_menu()