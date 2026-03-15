# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - CA1
# Flight Class

class Flight:
    # Init Constants
    __COMFORT_RATING_FLOOR = 0
    __COMFORT_RATING_CEILING = 5
    
    # Init method, sets default values
    def __init__(self, flight_code, destination=" ", pilot_name=" ", flight_category=" ", capacity_status=False, comfort_rating=__COMFORT_RATING_FLOOR):
        self.__flight_code = self.__validate_type(flight_code, str, "flight_code")
        self.__destination = self.__validate_type(destination, str, "destination")
        self.__pilot_name = self.__validate_type(pilot_name, str, "pilot_name")
        self.__flight_category = self.__validate_type(flight_category, str, "flight_category")
        self.__capacity_status = self.__validate_type(capacity_status, bool, "capacity_status")
        self.__comfort_rating = self.__validate_range(comfort_rating, self.__COMFORT_RATING_FLOOR, self.__COMFORT_RATING_CEILING, "comfort_rating")
    
    # Internal Type validation method
    def __validate_type(self, value, type, name):
        if not isinstance(value, type):
            raise ValueError(f"{name} must be type {type.__name__}")
        return value
    
    # Internal range validation method
    def __validate_range(self, value, floor, ceiling, name):
        if not isinstance(value, int):
            raise ValueError(f"{name} must be type int")
        elif not (floor <= value <= ceiling):
            raise ValueError(f"{name} must be between {floor} and {ceiling}")
        return value
    
    # Getter and Setter Methods
    def get_flight_code(self):
        return self.__flight_code
    
    def get_destination(self):
        return self.__destination
    
    def get_pilot_name(self):
        return self.__pilot_name
    
    def get_flight_category(self):
        return self.__flight_category
    
    def get_capacity_status(self):
        return self.__capacity_status
        
    def get_comfort_rating(self):
        return self.__comfort_rating
    
    def set_flight_code(self, flight_code):
        self.__flight_code = self.__validate_type(flight_code, str, "flight_code")
            
    def set_destination(self, destination):
        self.__destination = self.__validate_type(destination, str, "destination")
    
    def set_pilot_name(self, pilot_name):
        self.__pilot_name = self.__validate_type(pilot_name, str, "pilot_name")
        
    def set_flight_category(self, flight_category):
        self.__flight_category = self.__validate_type(flight_category, str, "flight_category")
        
    def set_capacity_status(self, capacity_status):
        self.__capacity_status = self.__validate_type(capacity_status, bool, "capacity_status")
        
    def set_comfort_rating(self, comfort_rating):
        self.__comfort_rating = self.__validate_range(comfort_rating, self.__COMFORT_RATING_FLOOR, self.__COMFORT_RATING_CEILING, "comfort_rating")


    def flight_at_capacity(self):
        # If flight is not currently full, set capacity_status to True
        if self.__capacity_status == False:
            self.__capacity_status = True
            return [True, "capacity_status is set to full"]
        else:
            return [False, "capacity_status already was set as full"]
        
        
    # Print methods
    def print_flight_details(self):
        print(f"flight_code: {self.get_flight_code()}")
        print(f"destination: {self.get_destination()}")
        print(f"pilot_name: {self.get_pilot_name()}")
        print(f"flight_category: {self.get_flight_category()}")
        print(f"capacity_status: {self.get_capacity_status()}")
        print(f"comfort_rating: {self.get_comfort_rating()}")

if __name__ == "__main__":
    print("Hello World!")
