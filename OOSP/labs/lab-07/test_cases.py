import unittest
import flight

'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA1 Test Cases
'''


class testCases(unittest.TestCase):    
    # Test valid init method
    def test_flight_valid_initialisation(self):
        flight_01 = flight.Flight("A001", "Dublin", "John Doe", "commercial", False, 1)
        flight_02 = flight.Flight("B002")
        
        self.assertEqual(flight_01.get_flight_code(), "A001")
        self.assertEqual(flight_01.get_destination(), "Dublin")
        self.assertEqual(flight_01.get_pilot_name(), "John Doe")
        self.assertEqual(flight_01.get_flight_category(), "commercial")
        self.assertEqual(flight_01.get_capacity_status(), False)
        self.assertEqual(flight_01.get_comfort_rating(), 1)
        
        self.assertEqual(flight_02.get_flight_code(), "B002")
        self.assertEqual(flight_02.get_destination(), " ")
        self.assertEqual(flight_02.get_pilot_name(), " ")
        self.assertEqual(flight_02.get_flight_category(), " ")
        self.assertEqual(flight_02.get_capacity_status(), False)
        self.assertEqual(flight_02.get_comfort_rating(), 0)
    
    # Test invalid init methods
    def test_flight_invalid_initialisation(self):
        # Ensure flight code is String
        with self.assertRaises(ValueError):
            flight.Flight(1)
            
        # Ensure destination is String
        with self.assertRaises(ValueError):
            flight.Flight("A001", destination=1)  
            
        # Ensure pilot_name is String
        with self.assertRaises(ValueError):
            flight.Flight("A001", pilot_name=1)  
          
        # Ensure flight_category must be String
        with self.assertRaises(ValueError):
            flight.Flight("A001", flight_category=1)    

        # Ensure capacity_status is bool
        with self.assertRaises(ValueError):
            flight.Flight("A001", capacity_status="true")  # capacity_status must be bool

        # Ensure comfort_rating must be int
        with self.assertRaises(ValueError):
            flight.Flight("A001", comfort_rating="1")
        
        # Ensure comfort_rating is within range
        with self.assertRaises(ValueError):
            flight.Flight("A001", comfort_rating=6)
    
    def test_getter_and_setters(self):
        flight_01 = flight.Flight("A001", "Dublin", "John Doe", "commercial", False, 1)
        flight_01.set_flight_code("B002")
        flight_01.set_destination("London")
        flight_01.set_pilot_name("Barry Lyndon")
        flight_01.set_flight_category("freight")
        flight_01.set_capacity_status(True)
        flight_01.set_comfort_rating(5)

        self.assertEqual(flight_01.get_flight_code(), "B002")
        self.assertEqual(flight_01.get_destination(), "London")
        self.assertEqual(flight_01.get_pilot_name(), "Barry Lyndon")
        self.assertEqual(flight_01.get_flight_category(), "freight")
        self.assertEqual(flight_01.get_capacity_status(), True)
        self.assertEqual(flight_01.get_comfort_rating(), 5)
    
    def test_setter_validation(self):
        flight_01 = flight.Flight("A001", "Dublin", "John Doe", "commercial", False, 1)
        
        # Ensure destination is String
        with self.assertRaises(ValueError):
            flight_01.set_flight_code(1234)
            
        # Ensure destination is String
        with self.assertRaises(ValueError):
            flight.Flight("A001", destination=1)  
            
        # Ensure pilot_name is String
        with self.assertRaises(ValueError):
            flight.Flight("A001", pilot_name=1)  
          
        # Ensure flight_category must be String
        with self.assertRaises(ValueError):
            flight.Flight("A001", flight_category=1)    

        # Ensure capacity_status is bool
        with self.assertRaises(ValueError):
            flight.Flight("A001", capacity_status="true")

        # Ensure comfort_rating must be int
        with self.assertRaises(ValueError):
            flight.Flight("A001", comfort_rating="1")
        
        # Ensure comfort_rating is within range
        with self.assertRaises(ValueError):
            flight.Flight("A001", comfort_rating=6)

    def test_flight_at_capacity_method(self):
        flight_01 = flight.Flight("A001")

        # capacity_status is False
        self.assertEqual(flight_01.flight_at_capacity(), [True, "capacity_status is set to full"])
        self.assertTrue(flight_01.get_capacity_status())

        # Calling method again should return False
        self.assertEqual(flight_01.flight_at_capacity(), [False, "capacity_status already was set as full"])

if __name__ == "__main__":
    unittest.main()