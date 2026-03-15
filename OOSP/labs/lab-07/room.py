# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab 7
# Room Class

class Room:
    # Init Class constants
    __SEASONAL_COST = {"peak_season": 250,
                       "regular_season": 150}
    
    # Init Class variables
    rooms_in_use = 0
    guests_in_hotel = 0
    current_season = "regular_season"
    
    # Initialisation method that takes in two variables mandatory arguments and allows values to be set for optional variables
    def __init__(self, room_number, maximum_guests, number_of_guests, nights_booked, in_use):
        self.__room_number = self.__validate_type(room_number, int, "room_number")
        self.__maximum_guests = self.__validate_type(maximum_guests, int, "maximum_guests")
        self.__number_of_guests = self.__validate_type(number_of_guests, int, "number_of_guests")
        self.__nights_booked = self.__validate_type(nights_booked, int, "nights_booked")
        self.__in_use = self.__validate_type(in_use, bool, "in_use")
    
    # Initialisation method that only takes in two variables mandatory arguments and sets defaults values
    def __init__(self, room_number, maximum_guests):
        self.__room_number = self.__validate_type(room_number, int, "room_number")
        self.__maximum_guests = self.__validate_type(maximum_guests, int, "maximum_guests")
        self.__number_of_guests = self.__validate_type(0, int, "number_of_guests")
        self.__nights_booked = self.__validate_type(0, int, "nights_booked")
        self.__in_use = self.__validate_type(False, bool, "in_use")
        
    # Internal Type validation method
    def __validate_type(self, value, type, name):
        if not isinstance(value, type):
            raise ValueError(f"{name} must be type {type.__name__}")
        return value
    
    # Getter and Setter Methods
    def get_room_number(self):
        return self.__room_number
    
    def get_maximum_guests(self):
        return self.__maximum_guests
    
    def get_number_of_guests(self):
        return self.__number_of_guests
    
    def get_nights_booked(self):
        return self.__nights_booked
    
    def get_in_use(self):
        return self.__in_use
    
    def set_room_number(self, room_number):
        self.__room_number = self.__validate_type(room_number, int, "room_number")
            
    def set_maximum_guests(self, maximum_guests):
        self.__maximum_guests = self.__validate_type(maximum_guests, int, "maximum_guests")
    
    def set_number_of_guests(self, number_of_guests):
        self.__number_of_guests = self.__validate_type(number_of_guests, int, "number_of_guests")
        
    def set_nights_booked(self, nights_booked):
        self.__nights_booked = self.__validate_type(nights_booked, int, "nights_booked")
        
    def set_in_use(self, in_use):
        self.__in_use = self.__validate_type(in_use, bool, "in_use")
        

    # Cost room function
    # cost = Room seasonal rate * nights_booked 
    def cost_room(self):
        return Room.__SEASONAL_COST[Room.current_season] * self.get_nights_booked()

    # Check in method
    # Takes in number_of_guests and nights_booked
    def check_in(self, number_of_guests, nights_booked):
        # Update instance variables
        self.set_number_of_guests(number_of_guests)
        self.set_nights_booked(nights_booked)
        self.set_in_use(True)
        
        # Update Class variables
        Room.rooms_in_use += 1
        Room.guests_in_hotel += self.get_number_of_guests()
    
    # Check out method
    def check_out(self):
        # Update Class variables
        Room.rooms_in_use -= 1
        Room.guests_in_hotel -= self.get_number_of_guests()

        # Update instance variables
        self.set_number_of_guests(0)
        self.set_nights_booked(0)
        self.set_in_use(False)
    
    # Print methods
    def print_room_details(self):
        print(f"room_number: {self.get_room_number()}")
        print(f"maximum_guests: {self.get_maximum_guests()}")
        print(f"number_of_guests: {self.get_number_of_guests()}")
        print(f"nights_booked: {self.get_nights_booked()}")
        print(f"in_use: {self.get_in_use()}")

    # Set season to string
    @classmethod
    def set_season(cls, season):
        cls.current_season = season


if __name__ == "__main__":
    # Create two rooms with appropriate argument
    room_01 = Room(1001, 2)
    room_02 = Room(1002, 4)
    
    # Print class variables to show total guests in hotel and total rooms in use    
    print(f"rooms_in_use={Room.rooms_in_use}")
    print(f"guests_in_hotel={Room.guests_in_hotel}")
    
    # Check in guests to both rooms using appropriate arguments
    room_01.check_in(1,1)
    room_02.check_in(2,2)
    
    # Print the cost of each room
    print(f"Cost of {room_01.get_room_number()}: €{room_01.cost_room()}")
    print(f"Cost of {room_02.get_room_number()}: €{room_02.cost_room()}")
    
    # Print the class variables to show total guests in hotel and total rooms in use
    print(f"rooms_in_use: {Room.rooms_in_use}")
    print(f"guests_in_hotel: {Room.guests_in_hotel}")

    # Check out guests from both rooms
    room_01.check_out()
    room_02.check_out()
        
    # Print the class variables to show total guests in hotel and total rooms in use
    print(f"rooms_in_use: {Room.rooms_in_use}")
    print(f"guests_in_hotel: {Room.guests_in_hotel}")
    
    # Change the season (peak season)
    Room.set_season("peak_season")
    
    # Check in another guest
    room_01.check_in(1, 1)
    
    # Print the cost of their room
    print(f"Cost of {room_01.get_room_number()}: €{room_01.cost_room()}")