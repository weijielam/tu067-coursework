class BasketBallPlayer:
    __player_name = ""
    __player_number = 0
    __player_fouls = 0
    __player_points = 0
    __player_on_court = False

    def __init__(self, name=None, number=None):
        if name is not None:
            self.__player_name = name
        if number is not None:
            self.__player_number = number
        self.__player_fouls = 0
        self.__player_points = 0
        self.__player_on_court = False

    def print_stats(self):
        print("Player Name:\t\t",self.__player_name)
        print("Player Number:\t\t",self.__player_number)
        print("Player Fouls:\t\t",self.__player_fouls)
        print("Player Points:\t\t",self.__player_points)
        print("Player On Court:\t",self.__player_on_court)

    def add_score(self,score_in):
        if score_in >=1 and score_in <=4:
            self.__player_points += score_in

    def add_foul(self):
        if self.__player_fouls < 5:
            self.__player_fouls += 1
        if self.__player_fouls >=5:
            self.__player_on_court = False
            print("Player was fouled out")
    
    def player_substitution(self):
        if self.__player_on_court == True:
            self.__player_on_court = False
            print("Player is now off court")
        elif self.__player_on_court == False  and self.__player_fouls < 5:
            self.__player_on_court = True
            print("Player on court")
        else:
            print("Player not allowed back on")



player = BasketBallPlayer("Stephen Curry", 30)
player.print_stats()
print("*******************************")
player.player_substitution()
score = int(input("Score: "))
print("*******************************")

player.add_score(score)
player.print_stats()
print("*******************************")
player.add_foul()
player.add_foul()
player.add_foul()
player.add_foul()
player.print_stats()
print("*******************************")
player.add_foul()
player.print_stats()
print("*******************************")
player.player_substitution()