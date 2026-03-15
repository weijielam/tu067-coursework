# NetChill Pseudocode/Software Architecture
Code blocks here are rough pseudocode used to outline the approach taken for each component of the NetChill application

# Application Workflow - `main.py`
Package imports, constants and variable declarations will be done at the beginning 

The StreamContent needs to be loaded from a CSV file which was previously provided (`StreamContent.csv`), this will be stored as a dictionary.

```
streamContent = read('StreamContent.csv')
```


The main menu will be a loop that keeps running until the user chooses to quit.
```
while(true):
    menu_option = select_menu_option()
    switch(menu_option)
        if menu_option == 1:
            add_new_content()
        elif menu_option == 2:
            add_rating_to_existing_content()
        elif menu_option == 3
            view_existing_content_and_ratings()
        elif menu_option == 4:
            exit()
        else:
            error()
```

## `add_new_content()`
```
content_type = input()
if content_type is valid:
    title = input()
    description = input()
    year = input()
    rating = input()
    if content_type == movie:
        running_time = input()
    elif content_type == tvshow:
        seasons = input()
        episodes = input()
    streamContent = new streamContent(title, description, year, rating, running_time, seasons, episodes)
    streamContentList.append(streamContent)     # append streamContent to content list in memory
    write('StreamContent.csv', streamContent)   # append streamContent entry to CSV

```

## `add_rating_()`
```
prompt user for input
title = user input
find matching content in dataset
    if title matches content.title
        prompt user to add rating
            add rating to dataset[content_index]
```

## `view_content_and_ratings()`
```
print available titles
prompt user for input (this will be the index of the content in the dataset)
retrieve content details
print subclass information
call summary static method from RatingSystem class
print out summary information
```

## `exit()`
```
break from loop and terminate program
```


## StreamContent
`StreamContent` will be a base class with the following properties
- `title` - `string`
- `description` - `string`
- `year` - `int`
- `rating` - `int` - valid range: `1-5`
  

I have changed rating to content_ratings which is a `list` in order to store the ratings.

There will be two subclasses: `Movie` and `TVShow` that inherit from `StreamContent`
(i.e. `Movie` and `TVShow` are a subclass of `StreamContent`)



### RatingSystem
RatingSystem is a Static Class to summarise the list of ratings

has a `summary` static method which takes in a list of integers and returns a dict of rating info