import turtle

ekran = turtle.Screen()
kalem = turtle.Turtle()
kalinlik = 3
hiz = 4
kalem.pensize(kalinlik)
kalem.speed(hiz)

def draw_shape(side_count, side_length, color):
    kalem.color(color)
    for i in range(side_count):
        kalem.forward(side_length)
        kalem.left(360/side_count)

kalem.penup()
kalem.goto(-260,0)
kalem.pendown()
draw_shape(4,80,"purple")

kalem.penup()
kalem.goto(-120,0)
kalem.pendown()
draw_shape(3,60,"pink")

kalem.penup()
kalem.goto(20,0)
kalem.pendown()
draw_shape(5,40,"red")

kalem.penup()
kalem.goto(160,0)
kalem.pendown()
draw_shape(6,30,"green")


def temizle():
    kalem.clear()

ekran.listen()
ekran.onkey(temizle,"Up")
ekran.onkey(temizle,"Down")

ekran.mainloop()
