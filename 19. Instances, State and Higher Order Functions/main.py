from turtle import Turtle, Screen
import random

isRaceOn = False
screen = Screen()

screen.setup(width=500, height=400)
userBet = screen.textinput(title="Make your bet", prompt="Which tutle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

yPositions = [-70, -40, -10, 20, 50, 80]
turtles = []

for tutleIndex in range(0,6):
    newTurtle = Turtle(shape="turtle")
    newTurtle.color(colors[tutleIndex])
    newTurtle.penup()
    newTurtle.goto(x=-230, y=yPositions[tutleIndex])
    turtles.append(newTurtle)


if userBet:
    isRaceOn = True

while isRaceOn:
    for turtle in turtles:
        if turtle.xcor() > 230:
            isRaceOn = False
            winningColor = turtle.pencolor()
            if winningColor == userBet:
                print(f"You have won! The {winningColor} turtle is the winner!")
            else:
                print(f"You have lost! The {winningColor} turtle is the winner!")
        randomDistance = random.randint(0, 10)
        turtle.forward(randomDistance)





screen.exitonclick()