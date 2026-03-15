'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2
'''

class StreamContent:
    # Init methods
    def __init__(self, title, description="No description given.", year="1900", content_ratings=[]):
        self.__title = self._validate_type(title, str, "title")
        self.__description = self._validate_type(description, str, "description")
        self.__year = self._validate_type(year, int, "year")
        self.__content_ratings = content_ratings
    
    # Internal Type validation method
    @classmethod
    def _validate_type(self, value, type, name):
        if not isinstance(value, type):
            raise ValueError(f"{name} must be type {type.__name__}")
        return value
    
    # Internal range validation method
    @classmethod
    def _validate_range(self, value, floor, ceiling, name):
        if not isinstance(value, int):
            raise ValueError(f"{name} must be type int")
        elif not (floor <= value <= ceiling):
            raise ValueError(f"{name} must be between {floor} and {ceiling}")
        return value
    
    # Internal positive number validation method (zero is not considered a positive number)
    @classmethod
    def _validate_non_zero(self, value, name):
        if not isinstance(value, int):
            raise ValueError(f"{name} must be type int")
        elif (value < 1):
            raise ValueError(f"{name} must be at least 1")
        return value
    
    # Getter and Setter Methods
    def get_title(self):
        return self.__title
    
    def get_description(self):
        return self.__description
    
    def get_year(self):
        return self.__year
    
    def get_content_ratings(self):
        return self.__content_ratings
    
    def set_title(self, title):
        self.__title = self._validate_type(title, str, "title")
            
    def set_description(self, description):
        self.__description = self._validate_type(description, str, "description")
    
    def set_year(self, year):
        self.__year = self._validate_type(year, int, "year")
        
    def set_content_ratings(self, content_ratings):
        self.__content_ratings = content_ratings
        
class Movie(StreamContent):
    def __init__(self, title, description, year, rating, running_time):
        super().__init__(title, description, year, rating)
        self.__running_time = self._validate_non_zero(running_time, "running_time")
    
    # Getter and Setter methods
    def get_running_time(self):
        return self.__running_time
    
    def set_running_time(self, running_time):
        self.__running_time = self._validate_non_zero(running_time, "running_time")
    
    # CSV output helper function
    def to_csv_row(self):
        return [
            "Movie",
            self.get_title(),
            self.get_description(),
            str(self.get_year()),
            str(self.get_running_time()),
            "",
            ""
        ]

class TVShow(StreamContent):
    def __init__(self, title, description, year, rating, seasons, episodes):
        super().__init__(title, description, year, rating)
        self.__seasons = self._validate_non_zero(seasons, "seasons")
        self.__episodes = self._validate_non_zero(episodes, "episodes")

    # Getter and Setter methods
    def get_seasons(self):
        return self.__seasons
    
    def get_episodes(self):
        return self.__episodes
    
    def set_seasons(self, seasons):
        self.__seasons = self._validate_non_zero(seasons, "seasons")
    
    def set_episodes(self, episodes):
        self.__episodes = self._validate_non_zero(episodes, "episodes")
    
    # CSV output helper function
    def to_csv_row(self):
        return [
            "TVShow",
            self.get_title(),
            self.get_description(),
            self.get_year(),
            "",
            self.get_seasons(),
            self.get_episodes()
        ]