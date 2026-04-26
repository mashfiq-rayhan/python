# # import colorgram

# # colors = colorgram.extract("image.jpg", 61)
# # rgbColors = []
# # for color in colors:
# #     r = color.rgb.r
# #     g = color.rgb.g
# #     b = color.rgb.b
# #     newClr = (r, g, b)
# #     rgbColors.append(newClr)

# # print(rgbColors)

color_list = [
    (237, 221, 110),
    (19, 110, 193),
    (224, 61, 94),
    (226, 151, 89),
    (119, 153, 209),
    (216, 127, 162),
    (143, 89, 46),
    (33, 196, 118),
    (149, 179, 16),
    (103, 106, 195),
    (200, 13, 34),
    (233, 57, 46),
    (242, 154, 185),
    (113, 193, 149),
    (189, 48, 82),
    (17, 183, 210),
    (145, 225, 173),
    (34, 52, 118),
    (134, 217, 235),
    (234, 172, 157),
    (197, 214, 5),
    (33, 37, 80),
    (8, 156, 117),
    (172, 176, 227),
    (86, 30, 34),
    (83, 33, 31),
    (254, 4, 46),
    (202, 18, 14),
    (67, 74, 47),
]


# from turtle import Turtle, Screen, colormode
# import random


# colormode(255)
# timmyTurtle = Turtle()
# timmyTurtle.speed("fastest")


# for _ in range(10):
#     timmyTurtle.dot(20, random.choice(colorList))
#     timmyTurtle.pen
#     timmyTurtle.forward(50)


# screen = Screen()
# screen.exitonclick()


import turtle as turtle_module
import random

turtle_module.colormode(255)
tim = turtle_module.Turtle()
tim.speed("fastest")
tim.penup()
tim.hideturtle()
# color_list = [(202, 164, 109), (238, 240, 245), (150, 75, 49), (223, 201, 135), (52, 93, 124), (172, 154, 40), (140, 30, 19), (133, 163, 185), (198, 91, 71), (46, 122, 86), (72, 43, 35), (145, 178, 148), (13, 99, 71), (233, 175, 164), (161, 142, 158), (105, 74, 77), (55, 46, 50), (183, 205, 171), (36, 60, 74), (18, 86, 90), (81, 148, 129), (148, 17, 20), (14, 70, 64), (30, 68, 100), (107, 127, 153), (174, 94, 97), (176, 192, 209)]
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)









screen = turtle_module.Screen()
screen.exitonclick()