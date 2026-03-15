'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2
'''

import data_handler
from rating_system import RatingSystem
from stream_content import Movie, TVShow

# Init Constants
__FILE_LOCATION = "../data/StreamContent.csv"
DEFAULT_RATING = 1

# Init dataset list
dataset = []  

# Method for loading CSV data into memory as StreamContent objects
def load_data_into_list(raw_data, dataset):
    try:
        # Parse each row in list
        for row in raw_data:
            # Parse Content Type
            # Add TVShow entry to dataset in memory
            if row['type'] == "TVShow":
                tv_show = TVShow(
                    row['title'],
                    row['description'],
                    int(row['year']),
                    [],
                    int(row['seasons']),
                    int(row['episodes'])
                )
                dataset.append(tv_show)
                
            # Add Movie entry to dataset in memory
            elif row['type'] == "Movie":
                movie = Movie(
                    row['title'], 
                    row['description'],
                    int(row['year']),
                    [],
                    int(row['running_time'])
                )
                dataset.append(movie)        
            
            # Print out row information that cannot be parsed correctly for error handling 
            else:
                print(f"Error processing row['type'] for row: {row}")     
    except (ValueError, KeyError) as error:
        print(f"Error parsing CSV file: {error}")
 
# Method for adding new TVShow or Movie
def add_new_content():
    print("---------------")
    print("Add New Content")
    print("---------------")

    # Ask if user wants to add a Movie or a TVShow 
    content_type = input("Enter Content Type: Movie/TVShow (m/t): ").strip().lower()
    if ((content_type != 'm') and (content_type != 't')):
        print("Invalid option")
        return False
    
    # Prompt for all required values
    title = input("title: ").strip()
    description = input("description: ").strip()
                    
    try:
        year = int(input("year: ").strip())
        rating = int(input("rating (1-5): ").strip())
        
        # Input validation
        if (rating < 1) or (rating > 5):
            print("INVALID. Rating must be between 1 and 5")
            return False

        
        if content_type == "m":
            running_time = int(input("running_time: ").strip())
            content = Movie(title, description, year, [rating], running_time)
        elif content_type == "t":
            seasons = int(input("seasons: ").strip())
            episodes = int(input("episodes: ").strip())
            content = TVShow(title, description, year, [rating], seasons, episodes)
        else:
            print("Invalid content_type, please select a valid option (m/t): ")
            return False
        
        confirm_add = input("Confirm to add the following content? (y/n): ").strip().lower()
        
        if (confirm_add == "y"):
            # Add StreamContent to memory
            dataset.append(content)
            # Write StreamContent to CSV file
            csv_row = content.to_csv_row()
            data_handler.add_row(__FILE_LOCATION, csv_row)
            return True
        elif (confirm_add == "n"):
            print("Content not added")
            return False
        else:
            print("Invalid option")
            return False
            
        
    except ValueError as e:
        print(f"Error: {e}")
        print("Please check the variables entered")
    
    # Validate input
    # Add to the list of content in memory and save back to the CSV file

# Method for adding a rating to content entry
def add_rating():
    print("---------------")    
    print("Add Rating")
    print("---------------")
    
    title = input("Enter title: ").strip()
    
    # Find matching content
    for (index, content) in enumerate(dataset):
        if(content.get_title() == title):
            choice = input(f"Confirm if you want to add rating to {title} {type(content).__name__} (y/n): ").strip().lower()
            # Handle single result
            # Get and validate rating
            if (choice == 'y'):
                while True:
                    try:
                        rating = int(input("Enter rating (1-5): ").strip())
                        if (1 <= rating <= 5):
                            new_ratings = content.get_content_ratings()
                            new_ratings.append(rating)
                            dataset[index].set_content_ratings(new_ratings)
                            break
                        else:
                            print("Rating must be between 1 and 5.")
                    except ValueError:
                        print("Rating must be an integer between 1 and 5.")

                print(f"Added rating {rating} to '{content.get_title()}'.")
            else:
                print(f"Rating not added for {title}")

def view_content_and_ratings():
    print("---------------")
    print("View Content and Ratings")
    print("---------------")

    # Print table of available titles
    for (index, content) in enumerate(dataset, start=1):
        print(f"{index} \t {content.get_title():<25} {type(content).__name__}")

    # Prompt user for input
    print("---------------")
    content_selection = int(input(f"Enter number (1-{len(dataset)}): ").strip().lower()) 
    content_selection -= 1
    
    # Get content details of selected entry
    title = dataset[content_selection].get_title()
    year = dataset[content_selection].get_year()
    description = dataset[content_selection].get_description()
    content_type = type(dataset[content_selection]).__name__
    
    # Show content details and rating summary
    # Print out StreamContent details
    print("---------------")
    print(f"Title: {title}")
    print(f"Year: {year}")
    print(f"Description: {description}")
    print(f"Type: {content_type}")
    print("---------------")
    
    # Print out subclass information
    if (content_type == "Movie"):
        print(f"Running Time: {dataset[content_selection].get_running_time()}")
    elif (content_type == "TVShow"):
        print(f"Seasons: {dataset[content_selection].get_seasons()}")
        print(f"Episodes: {dataset[content_selection].get_episodes()}")
    print("---------------")
    
    # Use static method to get rating information
    summary = RatingSystem.summary(content.get_content_ratings())

    # Print rating summary information from static method
    print("Ratings Summary:")
    print(f"\t Total Ratings: {summary['total_ratings']}")
    print(f"\t Highest: {summary['highest']}")
    print(f"\t Lowest: {summary['lowest']}")
    print(f"\t Average: {summary['average']}")
    print(f"\t Verdict: {summary['verdict']}")
    


# Print message informing user that program is terminating
def exit_program():
    print("---------------")
    print("Exiting program")
    print("---------------")

# Print message informing user picked an invalid option
def invalid_option():
    print("---------------")
    print("Invalid Option, please select option 1-4")
    print("---------------")

if __name__ == "__main__":
    # Load raw CSV file and init dataset structure
    raw_data = data_handler.csv_to_list(__FILE_LOCATION)    
    load_data_into_list(raw_data, dataset)
    # Confirm number of rows loaded from CSV file successfully.
    print(f"{len(dataset)} rows loaded from file {__FILE_LOCATION}")
    
    # Menu Loop
    menu_option = 0
    while menu_option != 4:
        try:
            # Prompt user for menu option selection
            print("--- NetChill Menu ---")
            print("1. Add New Content")
            print("2. Add Rating")
            print("3. View Content and Ratings")
            print("4. Exit")
                        
            menu_option = int(input("\nPlease enter menu option: \n"))

            # Add New Content
            if menu_option == 1:
                add_new_content()
                    
            # Add Rating
            elif menu_option == 2:
               add_rating()
            
            # View Content and Ratings
            elif menu_option == 3:
                view_content_and_ratings()
                
            # Exit loop and terminate program
            elif menu_option == 4:
                exit_program()
                break
            
            # Handle invalid integer options
            else:
                invalid_option()
                
        # Catch errors for quantity input not being a valid integer.
        except ValueError as e:
            print(f"Error: Input must be an integer: {e}")

