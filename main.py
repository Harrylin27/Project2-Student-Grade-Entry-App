"""
main.py
-------
Entry point for the ATM App.

Reference: "18 - Graphical User Interfaces.pdf", Slide 21
"""

from logic import *


def main():
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()