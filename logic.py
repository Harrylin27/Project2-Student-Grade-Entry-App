"""
logic.py
--------
Controller layer for the Grades App.

Reference: "18 - Graphical User Interfaces.pdf", Slide 21
"""

from PyQt6.QtWidgets import *
from gui import *
from student import Student
import csv


class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())
        self.button_submit.clicked.connect(lambda: self.submit())
        self.button_clear.clicked.connect(lambda: self.clear())

    def submit(self) -> None:
        """Validate inputs, create Student object, and save to CSV."""
        self.label_message.setText("")

        # Get name
        name = self.input_name.text().strip()
        if name == "":
            self.label_message.setText("Student name cannot be empty.")
            self.label_message.setStyleSheet("color: red;")
            return

        # Get score
        score = self.input_score.text().strip()
        try:
            score = float(score)
            if score < 0 or score > 100:
                raise ValueError
        except ValueError:
            self.label_message.setText("Score must be a number between 0 and 100.")
            self.label_message.setStyleSheet("color: red;")
            return

        # Create Student object and save to CSV
        student = Student(name, score)
        with open("grades.csv", "a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([student.get_name(), student.get_score(), student.get_letter_grade()])

        self.label_message.setText(
            f"Submitted! Score: {student.get_score():.1f} - Grade: {student.get_letter_grade()}"
        )
        self.label_message.setStyleSheet("color: green;")
        self.input_name.setText("")
        self.input_score.setText("")
        self.input_name.setFocus()

    def clear(self) -> None:
        """Clear all fields."""
        self.input_name.setText("")
        self.input_score.setText("")
        self.label_message.setText("")
        self.input_name.setFocus()