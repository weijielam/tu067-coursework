# Task 1
Animal Superclass
- Instance Variables
  - id
  - type
- Initializer
- Getter and Setters
- Display Details method

Greyhound(Animal) Subclass
- Instance Variables
  - name
  - sex
  - father (Greyhound object)
  - mother (Greyhound object)
  - number_of_litters
  - number_of_pups
- Initializer
  - random_id for id
  - type = greyhound
  - instance variables
- Getters and Setters
- Update Breeding Record method
  - Takes in (number_of_pups)
  - increment number of litters and number of pups
- Display Details method (overriden)

Main test
- Create two "parent" greyhound objects
- Create "child" greyhound  with greyhound "parents"
- update breeding record of "child" greyhound
- display details of child greyhound

# Task 2
Employee Superclass
- Instance Variables
  - name
  - employee number
  - wages per hour
  - number of hours worked per week
- Initializer
- Getter and Setters
- Calculate Salary method
- Print method

Trainee(Employee) Subclass
- Instance Variables
  - training hours
- Initializer
- Getter and Setters
- Calculate Salary method
- Print method

Main test
- Create Employee and Trainee objects
- print each one
