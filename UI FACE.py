import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import pyqtSlot
from PyQt5 import *
from PyQt5.QtWidgets import *
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Isaac and Nate GUI")
        self.setGeometry(700, 700, 700, 700)
        self.setWindowIcon(QIcon("b2ap3_thumbnail_y_u_no_got_memes_400.jpg"))
        button = QPushButton('button', self)
        if QPushButton == True:
            buttonpress =+ 1
            a = pyqtSlot(buttonpress)
            self.setGeometry(700,800,800,800)
            self.label =QTextBrowser(print("A"))
            
        button.setToolTip('Cookie Clicker')
        button.move(300, 300)

        
def main():
    i = 1
    app = QApplication(sys.argv)
    window = MainWindow()
    for i in range (i):
        i = i+1
        window.show()
        
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

MainWindow(print("Square"))

MainWindow.addAction.__builtins__
