import unittest
import exercise_1
import exercise_2
import exercise_3
import exercise_4

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 4
- Exercise: 1-4 Test Cases
"""

class TestStringMethods(unittest.TestCase):
    def test_exercise_1(self):
        self.assertEqual(exercise_1.even_or_odd(0), "even")
        self.assertEqual(exercise_1.even_or_odd(1), "odd")
        self.assertEqual(exercise_1.even_or_odd(2), "even")
        self.assertEqual(exercise_1.even_or_odd(3), "odd")
        self.assertEqual(exercise_1.even_or_odd(4), "even")

    def test_exercise_2(self):
        self.assertEqual(exercise_2.purchasing_policy(-1), "Cost is less than 0, technically you are making money??")
        self.assertEqual(exercise_2.purchasing_policy(5001), "Go to tender")
        self.assertEqual(exercise_2.purchasing_policy(2500), "Get quotes from three different suppliers")
        self.assertEqual(exercise_2.purchasing_policy(499), "Go ahead and order the item")

    def test_exercise_3(self):
        self.assertEqual(exercise_3.motor_tax_fee(1000), 150)
        self.assertEqual(exercise_3.motor_tax_fee(1001), 175)
        self.assertEqual(exercise_3.motor_tax_fee(1201), 200)
        self.assertEqual(exercise_3.motor_tax_fee(1401), 250)
        self.assertEqual(exercise_3.motor_tax_fee(1601), 300)
        self.assertEqual(exercise_3.motor_tax_fee(1801), 350)
        self.assertEqual(exercise_3.motor_tax_fee(2001), 500)
    
    def test_exercise_4(self):
        self.assertEqual(exercise_4.confirmation_status("PasswordSame1!","PasswordSame1!"), True)
        self.assertEqual(exercise_4.confirmation_status("PasswordSame1!","PasswordDif1!"), False)

if __name__ == "__main__":
    unittest.main()