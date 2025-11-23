# main.py
import sys
import os
from logic import MainWindow
from PyQt5.QtWidgets import QApplication
# Ensure data folder exists
os.makedirs("data", exist_ok=True)
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
