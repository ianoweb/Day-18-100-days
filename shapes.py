import turtle as t
import random

tim = t.Turtle()

colors = ["red", "green", "blue", "yellow", "cyan", "magenta", "DarkOrchid", "IndianRed", "DeepSkyBlue"]

def draw_shape(num_sides):
    angle = 360 / num_sides
    for _ in range(num_sides):
        tim.foward(100)
        tim.right(angle)


for shape_side_n in range(3, 11):
    tim.color(random.choice(colors))
    draw_shape(shape_side_n)

