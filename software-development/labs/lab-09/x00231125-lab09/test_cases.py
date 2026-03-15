import unittest
import exercise_1
import exercise_2
import exercise_3

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 9
- Exercise: 1-4 Test Cases
"""


class TestStringMethods(unittest.TestCase):
    def test_exercise_1(self):
        self.assertEqual(
            exercise_1.factorial(0), 1
        ),
        self.assertEqual(
            exercise_1.factorial(1), 1
        )
        self.assertEqual(
            exercise_1.factorial(2), 2
        )
        self.assertEqual(
            exercise_1.factorial(3), 6
        )
        self.assertEqual(
            exercise_1.factorial(4), 24
        )
        self.assertEqual(
            exercise_1.factorial(5), 120
        )

if __name__ == "__main__":
    # unittest.main()
    print("Hello World!")
