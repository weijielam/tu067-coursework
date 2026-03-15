# Main Menu pseudocode
```
create empty array of flights
while (true):
    print(menu_options)
    input = user_input()
    if input == 1:
        create a ﬂight object based on users input
        add this ﬂight object to the list of ﬂights in the system.
        display flight details on screen.
    if input == 2:
        prompt the user for the ﬂight code.
        ensure that ﬂight exists in the list.
        if flight exists:
            check if it is at_capacity
            update status to at_capacity
    if input == 3:
        iterates across flights list 
            call print_ﬂight_details() on each ﬂight object.
            if flight == at_capacity
        print total number of ﬂights at_capacity
        print number of ﬂights !at_capacity
    if input == 4:
        create dict for category_data
        iterate through flights array
            if category not in category_data 
                add [category, rating] to category_data
                init count of flight category to 1
            else:
                add rating to category
                    add rating to category_data[category][rating]
                    increment category_data[category][count]   
    if input == 5:
        exit
```