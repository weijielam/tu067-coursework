import unittest
import exercise_1
import exercise_2
import exercise_3

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 1-3 Test Cases
"""

class TestStringMethods(unittest.TestCase):
    def test_exercise_1(self):
        self.assertEqual(exercise_1.time_duration_in_seconds(0, 0, 0), 0)
        self.assertEqual(exercise_1.time_duration_in_seconds(0, 0, 60), 60)
        self.assertEqual(exercise_1.time_duration_in_seconds(0, 1, 0), 60)
        self.assertEqual(exercise_1.time_duration_in_seconds(1, 0, 0), 3600)
        self.assertEqual(exercise_1.time_duration_in_seconds(1, 60, 3600), 10800)

    def test_exercise_2(self):
        self.assertEqual(exercise_2.time_duration_in_hours_minutes_seconds(0), {'hours': 0, 'minutes': 0, 'seconds': 0})
        self.assertEqual(exercise_2.time_duration_in_hours_minutes_seconds(1), {'hours': 0, 'minutes': 0, 'seconds': 1})
        self.assertEqual(exercise_2.time_duration_in_hours_minutes_seconds(60), {'hours': 0, 'minutes': 1, 'seconds': 0})
        self.assertEqual(exercise_2.time_duration_in_hours_minutes_seconds(3600), {'hours': 1, 'minutes': 0, 'seconds': 0})
        self.assertEqual(exercise_2.time_duration_in_hours_minutes_seconds(3661), {'hours': 1, 'minutes': 1, 'seconds': 1})

    def test_exercise_3(self):
        self.assertEqual(exercise_3.profit_information(0, 0), {'chips_profit': 0.0, 'hamburger_profit': 0.0, 'total_profit': 0.0})
        self.assertEqual(exercise_3.profit_information(0, 1), {'chips_profit': 0.0, 'hamburger_profit': 0.55, 'total_profit': 0.55})
        self.assertEqual(exercise_3.profit_information(1, 0), {'chips_profit': 0.45, 'hamburger_profit': 0.0, 'total_profit': 0.45})
        self.assertEqual(exercise_3.profit_information(1, 1), {'chips_profit': 0.45, 'hamburger_profit': 0.55, 'total_profit': 1.0})

if __name__ == "__main__":
    unittest.main()