import unittest
import lab4_q1
import lab4_q2
import lab4_q3
import lab4_q4
'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 5
- Exercise: 1-3 Test Cases
IGNORE THIS FILE AS IT IS UNUSED
'''


class testCases(unittest.TestCase):
    def test_lab4_q1(self):
        self.assertEqual(
            lab4_q1.print_range(0, 5), [0,1,2,3,4,5]
        )
    def test_lab4_q2(self):
        self.assertEqual(
            lab4_q2.discount(100), 100
        ),
        self.assertEqual(
            lab4_q2.discount(100, 50), 50
        )
        
    def test_lab4_q3(self):
        self.assertEqual(
            lab4_q3.temperature_converter(celsius=100), 212
        ),
        self.assertEqual(
            lab4_q3.temperature_converter(fahrenheit=212), 101.988
        ),
        self.assertEqual(
            lab4_q3.temperature_converter(), None
        ),
        self.assertEqual(
            lab4_q3.temperature_converter(celsius=100, fahrenheit=212), 212
        )
        
    def test_lab4_q4(self):
        list_01 = [0,1]
        list_02 = [0,1,1]
        self.assertEqual(
            lab4_q4.list_contains(list_01, 1), False
        ),
        self.assertEqual(
            lab4_q4.list_contains(list_02, 1), True
        )

if __name__ == "__main__":
    unittest.main()
