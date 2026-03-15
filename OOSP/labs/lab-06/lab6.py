# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 6

# h1: cost_insurance = 1000 + 500 + 900 + 300 = 2700
# h2: cost_insurance = 1000 + 750 + 650 + 0 = 2400

class Hotel:
    # Initialize Constants
    BASE_INSURANCE = 1000

    # Init method, sets default values
    def __init__(self, name=" ", address=" ", year=0, rooms=0, spa=False):
        self.__name = name
        self.__address = address
        
        # Set year to 0 by default if negative
        if year < 0:
            self.__year = 0
        else: 
            self.__year = year

        # Set rooms to 0 by default if negative
        if rooms < 0:
            self.__rooms = 0
        else:
            self.__rooms = rooms
            
        self.__spa = spa
    
    # Insturance Surcharges Methods
    def year_of_build_surcharge(self):
        year = self.get_year()
        if year < 1950:
            return 1000
        elif year >= 1951 and year <= 1999:
            return 750
        elif year >= 2000: 
            return 500
        else:
            raise ValueError("Invalid Value for year")
        
    def number_of_rooms_surcharge(self):
        rooms = self.get_rooms()
        if rooms < 25:
            return 300
        elif rooms >= 25 and rooms <= 50:
            return 400
        elif rooms >= 51 and rooms <= 100: 
            return 650
        elif rooms > 100:
            return 900
        else:
            raise ValueError("Invalid Value for rooms")
    
    def spa_surcharge(self):
        if self.get_spa():
            return 300
        else:
            return 0
    
    def cost_insurance(self):
        surchages = self.year_of_build_surcharge() + self.number_of_rooms_surcharge() + self.spa_surcharge()
        return self.BASE_INSURANCE + surchages
    
    # Getter and Setter Methods
    def get_name(self):
        return self.__name
    
    def get_address(self):
        return self.__address
    
    def get_year(self):
        return self.__year
    
    def get_rooms(self):
        return self.__rooms
    
    def get_spa(self):
        return self.__spa
    
    def set_name(self, name):
        self.__name = name
    
    def set_address(self, address):
        self.__address = address
    
    def set_year(self, year):
        self.__year = year
    
    def set_rooms(self, rooms):
        self.__rooms = rooms
    
    def set_spa(self, spa):
        self.__spa = spa
    
    # Print methods
    def print_details(self):
        print(f"name: {self.get_name()}")
        print(f"address: {self.get_address()}")
        print(f"year: {self.get_year()}")
        print(f"rooms: {self.get_rooms()}")
        print(f"spa: {self.get_spa()}")

# Costs the average insurance of two hotels
def average_insurance_cost(hotel_01, hotel_02):
    return (hotel_01.cost_insurance() + hotel_02.cost_insurance())/2

if __name__ == "__main__":
    # Initialize h1 and h2 Hotel instances
    h1 = Hotel("Hotel Marion", "Ballsbridge", 2001, 200, True)
    h2 = Hotel("Hotel Laverly", "OConnell St", 1960, 90, False)
    
    print(h1.print_details())
    print(h2.print_details())
    
    # Print out hotel insurance cost + avg cost
    print(h1.cost_insurance())
    print(h2.cost_insurance())
    print(average_insurance_cost(h1, h2))