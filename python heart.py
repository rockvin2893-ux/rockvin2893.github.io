import turtle
import math
import time

# Setup layar
screen = turtle.Screen()
screen.title("Smooth Beating Heart")
screen.bgcolor("black")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.color("red", "red")
t.width(8)  # garis tebal

# Fungsi menggambar hati parametris
def draw_heart(scale):
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.begin_fill()

    for angle in range(360):
        a = math.radians(angle)
        x = 16 * math.sin(a)**3
        y = (13 * math.cos(a) -
             5 * math.cos(2*a) -
             2 * math.cos(3*a) -
             math.cos(4*a))

        t.goto(x * scale, y * scale)

    t.end_fill()

# Animasi berdenyut tebal & halus
while True:
    for i in range(60):
        t.clear()
        scale = 10 + math.sin(i / 4) * 1.5   # skala denyut (besar & tebal)
        draw_heart(scale)
        time.sleep(10)
