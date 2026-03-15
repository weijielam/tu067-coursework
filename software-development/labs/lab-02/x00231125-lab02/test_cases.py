import unittest
import exercise_1
import exercise_2
import exercise_3
import exercise_4

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 2
- Exercise: 1-4 Test Cases
"""

class TestStringMethods(unittest.TestCase):
    def test_exercise_1(self):
        self.assertEqual(exercise_1.fahrenheit_to_celsius(35), 1.6666666666666667)
        self.assertEqual(exercise_1.fahrenheit_to_celsius(32), 0.0)
        self.assertEqual(exercise_1.fahrenheit_to_celsius(98.6), 37.0)
        self.assertEqual(exercise_1.fahrenheit_to_celsius(212), 100.0)

    def test_exercise_2(self):
        self.assertEqual(exercise_2.time_to_cut_grass(0, 0), 0.0)
        self.assertEqual(exercise_2.time_to_cut_grass(2, 1), 1.0)
        self.assertEqual(exercise_2.time_to_cut_grass(60, 2), 60.0)
        self.assertEqual(exercise_2.time_to_cut_grass(5, 77), 192.5)

    def test_exercise_3(self):
        self.assertEqual(exercise_3.sum_difference_and_product(0, 0), {'sum': 0, 'difference': 0, 'product': 0})
        self.assertEqual(exercise_3.sum_difference_and_product(1, 1), {'sum': 2.0, 'difference': 0, 'product': 1.0})
        self.assertEqual(exercise_3.sum_difference_and_product(1.5, 2), {'sum': 3.5, 'difference': -0.5, 'product': 3})
        self.assertEqual(exercise_3.sum_difference_and_product(-5.0, 7.0), {'sum': 2.0, 'difference': -12.0, 'product': -35.0})

    def test_exercise_4(self):
        self.assertEqual(exercise_4.miles_to_kilometers(0), 0)
        self.assertEqual(exercise_4.miles_to_kilometers(1), 1.60935)
        self.assertEqual(exercise_4.miles_to_kilometers(60), 96.561)
        self.assertEqual(exercise_4.miles_to_kilometers(100), 160.935)

if __name__ == "__main__":
    unittest.main()