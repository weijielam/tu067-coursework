# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - CA1
# Code reused from lab1 submission

from flight import Flight

menu_option = 0
flights = []

while menu_option != 5:
    try:
        print("\t*****************************")
        print("\t*       Menu                *")
        print("\t*****************************")
        print("\t* 1) Add flight             *")
        print("\t* 2) Set flight capacity    *")
        print("\t* 3) Print flight details   *")
        print("\t* 4) Display average rating *")
        print("\t*****************************")
        print("\t* 5) Exit                   *")
        print("\t*****************************")
        
        menu_option = int(input("\tPlease enter menu option: "))

        # Add flight
        if menu_option == 1:
            
            input_params = {}
            
            # Take in parameters for Flight instance
            input_params['flight_code'] = input("\tPlease enter flight_code: ")
            if (input_params['flight_code'] == ""):
                print("INVALID, flight_code requires valid input")
                # Go back to main menu if no flight_code entered
                continue
            
            # Set default values for params if empty string
            input_params['destination'] = input("\tPlease enter destination: ").strip() or "NO_DESTINATION"
            input_params['pilot_name'] = input("\tPlease enter pilot_name: ").strip() or "NO_PILOT_NAME"
            input_params['flight_category'] = input("\tPlease enter flight_category: ").strip() or "NO_FLIGHT_CATEGORY"
            # Set capacity_status False by default
            input_params['capacity_status'] = False 

            try:
                input_params['comfort_rating'] = int(input("\tPlease enter comfort_rating (0-5): ")) or 0
            except ValueError:
                print("Invalid comfort_rating input, defaulting to 0")

            # Create the flight object with dynamic parameters unpacked
            new_flight = Flight(**input_params)
            new_flight.print_flight_details()
            
            # Check if flight_code is already in flights array
            # If flight_code already exists, inform user
            already_added = False
            for flight in flights:
                if flight.get_flight_code() == input_params['flight_code']:
                    already_added = True
                    print(f"Flight {input_params['flight_code']} already exists")
                    break

            # If flight_code doesn't exist just append new_flight to existing list
            if already_added == False:
                flights.append(new_flight)

        # Set flight capacity
        elif menu_option == 2:
            # Take input from user
            flight_code = input("\tPlease enter flight_code: ")
            exists = False
            # Iterate through flights array
            for flight in flights:
                # If flight found
                if flight.get_flight_code() == flight_code:
                    exists = True
                    # Set flight to at capacity
                    result = flight.flight_at_capacity()
                    # Print result string returned
                    print(result[1])
                    break
            
            if exists == False:
                print(f"\tFlight {flight_code} does not exist")
                

        # Show flights
        elif menu_option == 3:
            total_flights = len(flights)
            flights_at_capacity = 0
            
            # 
            for flight in flights:
                if (flight.get_capacity_status()):
                    flights_at_capacity += 1
                print("**********************")
                flight.print_flight_details()
                print("**********************")
            
            print(f"\tflights_at_capacity: {flights_at_capacity}")
            print(f"\tflights_not_at_capacity: {total_flights - flights_at_capacity}")


        # Display average flight ratings
        elif menu_option == 4:
            # create dict for category data
            category_data = {} 

            # iterate through flights array
            for flight in flights:
                category = flight.get_flight_category()
                rating = flight.get_comfort_rating()
                # Add category to category_data and init count
                if category not in category_data:
                    category_data[category] = [rating, 1] 
                else:
                    # Add rating to category
                    category_data[category][0] += rating
                    # Increment cateory count
                    category_data[category][1] += 1     

            # Print each category average
            print("\tAverage flight ratings:")
            for category, (total_rating, count) in category_data.items():
                average = total_rating / count
                print(f"\tCategory: {category} \tAverage: {average:.2f}")

        # Exit
        elif menu_option == 5:
            pass
    # Catch errors for quantity input not being a valid number.
    except ValueError:
        print("Error: Input must be a number")