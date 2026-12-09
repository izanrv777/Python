import random
import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")

player = turtle.Turtle()
player.shape("turtle")
player.penup()

goal = turtle.Turtle()
goal.shape("circle")
goal.penup()
goal.goto(random.randint(-200, 200), random.randint(-200, 200))

points = 0

def up():       player.sety(player.ycor() + 20)
def down():     player.sety(player.ycor() - 20)
def left():     player.setx(player.xcor() - 20)
def right():    player.setx(player.xcor() + 20)

screen.listen()
screen.onkey(up, "Up")
screen.onkey(down, "Down")
screen.onkey(left, "Left")
screen.onkey(right, "Right")

while True:
    screen.update()
    if player.distance(goal) < 20:
        points += 1
        print(f"Points: {points}")
        goal.goto(random.randint(-200, 200), random.randint(-200, 200))