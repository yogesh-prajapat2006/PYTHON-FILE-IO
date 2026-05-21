from turtle import *
from colorsys import *

speed(0)
bgcolor("black")




h = 0
for i in range(100):
    c = hsv_to_rgb(h, 1, 1)
    penup()
    goto(0, -250)
    pendown()
    color("white")
    write("Yogesh", align="center", font=("Comic Sans MS", 25, "bold"))
    h += 0.01

done()


