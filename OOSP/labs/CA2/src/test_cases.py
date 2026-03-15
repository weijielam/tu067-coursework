'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2 Test Cases
'''

import unittest
from stream_content import StreamContent, TVShow, Movie
from rating_system import RatingSystem

class testCases(unittest.TestCase):    
    
    # Test valid init method for StreamContent and its subclasses Movie and TVShow
    def test_streamContent_valid_initialisation(self):
        streamContent_01 = StreamContent("John Wick", "John Wick kills people", 2013, 5)
        self.assertEqual(streamContent_01.get_title(), "John Wick")
        self.assertEqual(streamContent_01.get_description(), "John Wick kills people")
        self.assertEqual(streamContent_01.get_year(), 2013)
        self.assertEqual(streamContent_01.get_content_ratings(), 5)
        
        movie_01 = Movie("John Wick", "John Wick kills people", 2013, 5, 120)
        self.assertEqual(movie_01.get_title(), "John Wick")
        self.assertEqual(movie_01.get_description(), "John Wick kills people")
        self.assertEqual(movie_01.get_year(), 2013)
        self.assertEqual(movie_01.get_content_ratings(), 5)
        self.assertEqual(movie_01.get_running_time(), 120)
        
        tv_show_01 = TVShow("The Sopranos", "Tony Soprano is depressed", 2005, 5, 8, 12)
        self.assertEqual(tv_show_01.get_title(), "The Sopranos")
        self.assertEqual(tv_show_01.get_description(), "Tony Soprano is depressed")
        self.assertEqual(tv_show_01.get_year(), 2005)
        self.assertEqual(tv_show_01.get_content_ratings(), 5)
        self.assertEqual(tv_show_01.get_seasons(), 8)
        self.assertEqual(tv_show_01.get_episodes(), 12)
        
    # Test RatingSystem static method
    def test_RatingSystem_valid_initialisation(self):
        average_three = [3,3,3]
        self.assertEqual(RatingSystem.summary(average_three), {
            "total_ratings": 3,
            "highest": 3,
            "lowest": 3,
            "average": 3,
            "verdict": "Liked"
        })
        average_one = [1]
        self.assertEqual(RatingSystem.summary(average_one), {
            "total_ratings": 1,
            "highest": 1,
            "lowest": 1,
            "average": 1,
            "verdict": "Disliked"
        })
        average_five = [5,5,5,5,5]
        self.assertEqual(RatingSystem.summary(average_five), {
            "total_ratings": 5,
            "highest": 5,
            "lowest": 5,
            "average": 5,
            "verdict": "Loved"
        })
    
    # Test to_csv() methods
    def test_to_csv_methods(self):
        movie_01 = Movie("John Wick", "John Wick kills people", 2013, 5, 120)
        self.assertEqual(movie_01.to_csv_row(), ['Movie', 'John Wick', 'John Wick kills people', '2013', '120', '', ''])
        
        tv_show_01 = TVShow("The Sopranos", "Tony Soprano is depressed", 2005, 5, 8, 12)
        self.assertEqual(tv_show_01.to_csv_row(), ['TVShow', 'The Sopranos', 'Tony Soprano is depressed', 2005, '', 8, 12])
      
     
if __name__ == "__main__":
    unittest.main()