'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab 8
'''
from typing import Optional
import random

# Init Constants
TYPE_GREYHOUND = "greyhound"

# Animal superclass
class Animal:
    # Initialisation method
    def __init__(self, id: int, type: str):
        self.__id = id
        self.__type = type
    
    # Getter and Setter Methods
    def get_id(self):
        return self.__id
    
    def get_type(self):
        return self.__type
    
    def set_id(self, id: int):
        self.__id = id
            
    def set_type(self, type: str):
        self.__type = type
        
    # Display details method
    def display_details(self):
        print("animal:")
        print(f"id: {self.get_id()}") 
        print(f"type: {self.get_type()}")

# Greyhound subclass
class Greyhound(Animal):
    # Initialisation method
    def __init__(self, name: str, sex: str, father: Optional['Greyhound'] = None, mother: Optional['Greyhound'] = None):
        __greyhound_id = random.randint(1000, 9999)
        super().__init__(__greyhound_id, TYPE_GREYHOUND) 
        
        self.__name = name
        self.__sex = sex
        
        # Check if param passed in is Greyhound object or none
        if father is not None and not isinstance(father, Greyhound):
            raise TypeError("father must be Greyhound or None")
        self.__father = father
        
        # Check if param passed in is Greyhound object or None
        if mother is not None and not isinstance(mother, Greyhound):
            raise TypeError("mother must be Greyhound or None")
        self.__mother = mother
        self.__number_of_litters = 0
        self.__number_of_pups = 0
    
    # Getter and Setter methods
    def get_name(self):
        return self.__name
    
    def get_sex(self):
        return self.__sex
    
    def get_father(self):
        return self.__father
    
    def get_mother(self):
        return self.__mother
    
    def get_number_of_litters(self):
        return self.__number_of_litters
    
    def get_number_of_pups(self):
        return self.__number_of_pups
    
    def set_name(self, name: str):
        self.__name = name
        
    def set_sex(self, sex: str):
        self.__sex = sex
        
    # Update total breeding record
    def update_breeding_record(self, pups_produced: int):
        if not isinstance(pups_produced, int) or pups_produced <= 0:
            raise ValueError("Pups produced must be positive integer")
        
        # Increment litters and number of pups
        self.__number_of_litters += 1
        self.__number_of_pups += pups_produced

    # Display details method                
    def display_details(self):
        super().display_details()
        print(f"name: {self.get_name()}")
        print(f"sex: {self.get_sex()}")
        print(f"father: {self.get_father().get_name() if self.get_father() else 'UNKNOWN'}")
        print(f"mother: {self.get_mother().get_name() if self.get_mother() else 'UNKNOWN'}")
        print(f"litters: {self.get_number_of_litters()}")
        print(f"pups: {self.get_number_of_pups()}")

# Test Case as specified in requirements
if __name__ == "__main__":
    # Create Animal Object:
    animal_fish = Animal(1, "fish")
    animal_fish.display_details()
    
    # Create Greyhound objects
    greyhound_tom_foley = Greyhound("Tom Foley", "male")
    greyhound_the_late_late_show = Greyhound("The Late Late Show", "female")
    greyhound_mrs_flash = Greyhound("Mrs Flash", "female", greyhound_tom_foley, greyhound_the_late_late_show)
    
    # Breed twice
    greyhound_mrs_flash.update_breeding_record(4)
    greyhound_mrs_flash.update_breeding_record(5)
    
    # Display details
    print("----------")
    greyhound_mrs_flash.display_details()
