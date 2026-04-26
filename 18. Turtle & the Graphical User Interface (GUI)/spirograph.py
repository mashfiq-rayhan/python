from turtle import Turtle, Screen, colormode
import random

def randomColor():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b)
    return color

timmyTurtle = Turtle()
timmyTurtle.shape("turtle")
timmyTurtle.speed("fastest")
colormode(255)

def drawSpirograph(gapSize):
    for _ in range(int(360 / gapSize)):
        timmyTurtle.color(randomColor())
        timmyTurtle.circle(100)
        timmyTurtle.setheading(timmyTurtle.heading() + gapSize)

drawSpirograph(5)

screen = Screen()
screen.exitonclick()
