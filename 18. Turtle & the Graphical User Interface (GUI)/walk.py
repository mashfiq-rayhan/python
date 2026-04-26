from turtle import Turtle, Screen, colormode
import random

timmyTurtle = Turtle()
timmyTurtle.shape("turtle")
timmyTurtle.speed("fastest")
timmyTurtle.pensize(10)
colormode(255)

def randomColor():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    randClr = (r, g, b)
    return randClr

directions = [0, 90, 180, 270]


for _ in range(200):
    timmyTurtle.color(randomColor())
    timmyTurtle.forward(30)
    timmyTurtle.setheading(random.choice(directions))


screen = Screen()
screen.exitonclick()
