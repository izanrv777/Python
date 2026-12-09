import random

class Player:
    
    #Inittiate the propperties of Player
    def __init__(self, name, lives, points):
        self.name = name
        self.lives = lives
        self.points = points

    def lose_health(self):
        self.lives -= 1

    def score_points(self):
        self.points += 1
        print(f"{self.name} score 1 point. Now, have {self.points}", end=" ")
        if self.points == 1: print("point")
        else: print("points")

    def show(self):
        print(f"{self.name} have {self.lives}", end=" ")
        if self.lives == 1: print("life left")
        else: print("lifes left")

Max = Player("Max", 3, 0)
Leah = Player("Leah", 3, 0)

turn = random.randint(1,2)

while(Max.lives > 0 and Leah.lives > 0):
    guess = random.randint(1, 4)

    if turn == 1:
        maxTry = int(input(Max.name + ", guess the number between 1 and 4: "))

        if maxTry == guess: 
            Leah.lose_health()
            Leah.show()
            Max.score_points()
            continue
        else: 
            print("Incorrect, turn of Leah")
            print()
            turn = 2
    
    elif turn == 2:
        leahTry = int(input(Leah.name + ", guess the number between 1 and 4: "))
        if leahTry == guess: 
            Max.lose_health()
            Max.show()
            Leah.score_points()
            continue
        else: 
            print("Incorrect, turn of Max")
            print()
            turn = 1

if Max.lives > Leah.lives:
    print()
    print("Max wins!")
else: 
    print()
    print("Leah wins!")