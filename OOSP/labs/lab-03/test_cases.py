import unittest
import lab3_q1
import lab3_q2
import lab3_q3
import lab3_q4
'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 1-4 Test Cases
'''


class testCases(unittest.TestCase):
    def test_lab3_q2(self):
        self.assertLess(
            lab3_q2.generate_random_number(0, 100), 101
        ),
        self.assertEqual(
            len(lab3_q2.generate_random_numbers(10, 0, 100)), 10
        )
        
    def test_lab3_q3(self):
        self.assertEqual(
            lab3_q3.generate_odd_numbers(0, 5), [1,3,5]
        )
        
    def test_lab3_q4(self):
        self.assertEqual(
            lab3_q4.compare_string_lengths('a','abc'), 'abc'
        ),
        self.assertEqual(
            lab3_q4.compare_string_lengths('abc','a'), 'abc'
        ),
        self.assertEqual(
            lab3_q4.compare_string_lengths('a','a'), 'a and a are both the same length'
        )

if __name__ == "__main__":
    unittest.main()
