from turtle import Turtle, Screen

timm = Turtle()

for _ in range(4):
    timm.forward(100)
    timm.right(90)


screen = Screen()
screen.exitonclick()