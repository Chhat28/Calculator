import sys
from PyQt6.QtWidgets import  QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QGridLayout
from PyQt6.QtCore import Qt

class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")
        self.setFixedSize(350, 500)

        #ah nis style sheet bos calculator(botton...) 
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
            }
            QLineEdit { 
                background-color: #2d2d2d;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 15px;
                font-size: 30px;
            }
            QPushButton {
                background-color: #3c3f41;
                color: white;
                border: none;
                border-radius: 12px;
                font-size: 20px;
                min-height: 65px;
            }
            QPushButton:hover {
                background-color: #4f5355;
            }
            QPushButton:pressed {
                background-color: #5f6368;
            }
        """)
        self.top_btn = """
            QPushButton {
                background-color: #788281;
                color: white;
                border: none;
                border-radius: 12px;
                font-size: 20px;
                min-height: 65px;
            }
            QPushButton:hover {
                background-color: #909998;
            }
            QPushButton:pressed {
                background-color: #6a7372;
            }
            """
        self.orange_btn = """
            QPushButton {
                background-color: #f57c00;
                color: white;
                border: none;
                border-radius: 12px;
                font-size: 20px;
                min-height: 65px;
            }
            QPushButton:hover {
                background-color: #fb8c00;
            }
            QPushButton:pressed {
                background-color: #ef6c00;
            }
            """

        main_layout = QVBoxLayout()

        #pkert calculate display (top)
        self.display = QLineEdit()
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setReadOnly(True) #use ah nis for: kom oy user type direct pi keyboard
        main_layout.addWidget(self.display)
        grid = QGridLayout() #for our btn, label row and column vea show jea grid

        # ot use loop, so create btn one by one
        self.btn_C = QPushButton("C")
        self.btn_C.setStyleSheet(self.top_btn)
        self.btn_back = QPushButton("⌫")
        self.btn_back.setStyleSheet(self.top_btn)
        self.btn_percent = QPushButton("%")
        self.btn_percent.setStyleSheet(self.top_btn)
        self.btn_div = QPushButton("/")
        self.btn_div.setStyleSheet(self.orange_btn)
        self.btn_7 = QPushButton("7") 
        self.btn_8 = QPushButton("8")
        self.btn_9 = QPushButton("9")
        self.btn_mul = QPushButton("*")
        self.btn_mul.setStyleSheet(self.orange_btn)
        self.btn_4 = QPushButton("4")
        self.btn_5 = QPushButton("5")
        self.btn_6 = QPushButton("6")
        self.btn_sub = QPushButton("-")
        self.btn_sub.setStyleSheet(self.orange_btn)
        self.btn_1 = QPushButton("1")
        self.btn_2 = QPushButton("2")
        self.btn_3 = QPushButton("3")
        self.btn_add = QPushButton("+")
        self.btn_add.setStyleSheet(self.orange_btn)
        self.btn_0 = QPushButton("0")
        self.btn_dot = QPushButton(".")
        self.btn_equal = QPushButton("=")
        self.btn_swtich = QPushButton("+/-")
        self.btn_equal.setStyleSheet(self.orange_btn)

        # ah nis dak btn tv tam row and column in grid
        grid.addWidget(self.btn_C, 0,1)
        grid.addWidget(self.btn_back, 0,0)
        grid.addWidget(self.btn_percent, 0,2)
        grid.addWidget(self.btn_div, 0,3)
        grid.addWidget(self.btn_7, 1,0)
        grid.addWidget(self.btn_8, 1,1)
        grid.addWidget(self.btn_9, 1,2)
        grid.addWidget(self.btn_mul, 1,3)
        grid.addWidget(self.btn_4, 2,0)
        grid.addWidget(self.btn_5, 2,1)
        grid.addWidget(self.btn_6, 2,2)
        grid.addWidget(self.btn_sub, 2,3)
        grid.addWidget(self.btn_1, 3,0)
        grid.addWidget(self.btn_2, 3,1)
        grid.addWidget(self.btn_3, 3,2)
        grid.addWidget(self.btn_add, 3,3)
        grid.addWidget(self.btn_0, 4,1)
        grid.addWidget(self.btn_dot, 4,2)
        grid.addWidget(self.btn_swtich, 4,0)
        grid.addWidget(self.btn_equal, 4,3)

        #connect btn to function
        self.btn_C.clicked.connect(self.btn_clicked)
        self.btn_back.clicked.connect(self.btn_clicked)
        self.btn_percent.clicked.connect(self.btn_clicked)
        self.btn_div.clicked.connect(self.btn_clicked)
        self.btn_7.clicked.connect(self.btn_clicked)
        self.btn_8.clicked.connect(self.btn_clicked)
        self.btn_9.clicked.connect(self.btn_clicked)
        self.btn_mul.clicked.connect(self.btn_clicked)
        self.btn_4.clicked.connect(self.btn_clicked)
        self.btn_5.clicked.connect(self.btn_clicked)
        self.btn_6.clicked.connect(self.btn_clicked)
        self.btn_sub.clicked.connect(self.btn_clicked)
        self.btn_1.clicked.connect(self.btn_clicked)
        self.btn_2.clicked.connect(self.btn_clicked)
        self.btn_3.clicked.connect(self.btn_clicked)
        self.btn_add.clicked.connect(self.btn_clicked)
        self.btn_0.clicked.connect(self.btn_clicked)
        self.btn_dot.clicked.connect(self.btn_clicked)
        self.btn_swtich.clicked.connect(self.btn_clicked)
        self.btn_equal.clicked.connect(self.btn_clicked)

        main_layout.addLayout(grid)
        self.setLayout(main_layout)

    def btn_clicked(self):
        button = self.sender().text()
        if button == "C":
            self.display.clear()
        elif button == "⌫":
            self.display.setText(self.display.text()[:-1])
        elif button == "+/-":
            self.display.setText(str(int(self.display.text()) * -1))
        elif button == "=":
            try:
                expression = self.display.text().replace("%", "/100") 
                result = eval(expression)
                self.display.setText(str(result))
            except:
                self.display.setText("Error")
        else:
            self.display.setText(self.display.text() + button) 

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())