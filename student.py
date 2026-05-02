"""
student.py
----------
Model layer for the Grades App.
Contains the Student class.

Reference: "17 - Object Oriented Programming.pdf"
"""


class Student:
    """Represents a student with a name and a score."""

    def __init__(self, name: str, score: float) -> None:
        """
        Initialize a Student object.

        Args:
            name:  The student's full name.
            score: The student's score (0-100).
        """
        self.__name = name
        self.__score = score

    def get_name(self) -> str:
        """Return the student's name."""
        return self.__name

    def get_score(self) -> float:
        """Return the student's score."""
        return self.__score

    def get_letter_grade(self) -> str:
        """
        Return the letter grade based on the score.

        Returns:
            'A' for 90+, 'B' for 80+, 'C' for 70+, 'D' for 60+, 'F' otherwise.
        """
        if self.__score >= 90:
            return 'A'
        elif self.__score >= 80:
            return 'B'
        elif self.__score >= 70:
            return 'C'
        elif self.__score >= 60:
            return 'D'
        else:
            return 'F'
