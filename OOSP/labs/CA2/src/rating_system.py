'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2
'''

class RatingSystem:
    AVERAGE_FLOOR = 1.4
    AVERAGE_CEILING = 3.9

    DISLIKED = "Disliked"
    LIKED = "Liked"
    LOVED = "Loved"
    NO_RATINGS = "Unrated. Please add a Rating"

    @staticmethod
    def summary(ratings):
        # Get rating statistics from ratings list (of integers)
        # If list is empty (i.e. no ratings) - return dict with default zero values
        if len(ratings) == 0:
            return {
                "total_ratings": 0,
                "highest": 0,
                "lowest": 0,
                "average": 0,
                "verdict": RatingSystem.NO_RATINGS 
            }
        
        # Get list statistics
        total = sum(ratings)
        highest = max(ratings)
        lowest = min(ratings)
        average = total/len(ratings)
        
        # Calculate verdict based on average value
        if (average <= RatingSystem.AVERAGE_FLOOR):
            verdict = RatingSystem.DISLIKED
        elif (RatingSystem.AVERAGE_FLOOR <= average <= RatingSystem.AVERAGE_CEILING):
            verdict = RatingSystem.LIKED
        else:
            verdict = RatingSystem.LOVED
        
        # Return dictionary of rating summary
        return {
            "total_ratings": len(ratings),
            "highest": highest,
            "lowest": lowest,
            "average": average,
            "verdict": verdict
        }