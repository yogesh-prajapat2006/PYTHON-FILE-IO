from turtle import*
from colorsys import*
tracer(50)
bgcolor("black")
pensize(2)
h=0
for i in range(350):
    h+=0.0021
    c=hsv_to_rgb(h,1,1)
    color(c)
    goto(0,0)
    write(")
    h += 0.0001

done()