import unittest
import exercise_1
import exercise_2

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 7
- Exercise: 1-3 Test Cases
"""


class TestStringMethods(unittest.TestCase):
    def test_exercise_1(self):
        self.assertEqual(
            exercise_1.total_sum_of_numbers_between(1, 100), 5050
        ),
        self.assertEqual(
            exercise_1.total_sum_of_numbers_between(50, 100), 3825
        )

    def test_exercise_2(self):
       self.assertEqual(
            exercise_2.average(15.0, 5), 3
        )

if __name__ == "__main__":
    # unittest.main()
    print("Hello World!")
