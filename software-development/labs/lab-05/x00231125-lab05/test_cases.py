import unittest
import exercise_1
import exercise_2

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 5
- Exercise: 1-2 Test Cases
"""


class TestStringMethods(unittest.TestCase):
    def test_exercise_1(self):
        self.assertEqual(
            exercise_1.area_and_volume(0),
            {"area": "ERROR. INVALID RADIUS.", "volume": "ERROR. INVALID RADIUS."},
        )
        self.assertEqual(
            exercise_1.area_and_volume(-1),
            {"area": "ERROR. INVALID RADIUS.", "volume": "ERROR. INVALID RADIUS."},
        )
        self.assertEqual(
            exercise_1.area_and_volume(1),
            {"area": 3.142857142857143, "volume": 4.19047619047619},
        )
        self.assertEqual(
            exercise_1.area_and_volume(1.5),
            {"area": 7.071428571428571, "volume": 14.14285714285714},
        )

    def test_exercise_2(self):
        self.assertEqual(
            exercise_2.pay_information(0),
            {
                "hours_worked": 0,
                "standard_pay_amount": 0,
                "overtime_pay_amount": 0,
                "gross_pay": 0,
                "total_tax": 0,
                "net_pay": 0
            },
        )
        self.assertEqual(
            exercise_2.pay_information(1),
            {
                "hours_worked": 1,
                "standard_pay_amount": 35,
                "overtime_pay_amount": 0,
                "gross_pay": 35,
                "total_tax": 0,
                "net_pay": 35
            },
        )
        self.assertEqual(
            exercise_2.pay_information(39),
            {
                "hours_worked": 39,
                "standard_pay_amount": 1365,
                "overtime_pay_amount": 0,
                "gross_pay": 1365,
                "total_tax": 213.9576923076923,
                "net_pay": 1151.0423076923078
            },
        )
        self.assertEqual(
            exercise_2.pay_information(40),
            {
                "hours_worked": 40,
                "standard_pay_amount": 1365,
                "overtime_pay_amount": 50,
                "gross_pay": 1415,
                "total_tax": 224.4576923076923,
                "net_pay": 1190.5423076923078
            },
        )

if __name__ == "__main__":
    unittest.main()
