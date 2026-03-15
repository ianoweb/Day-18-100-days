import turtle as t
import random

tim = t.Turtle()

colors = ["red", "green", "blue", "yellow", "cyan", "magenta", "DarkOrchid", "IndianRed", "DeepSkyBlue"]
directions = [0, 90, 180, 270]
tim.pensize(15)
tim.speed("fastest")


for _ in range(200):
    tim.color(random.choice(colors))
    tim.forward(30)
    tim.setheading(random.choice(directions))