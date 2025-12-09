import turtle
ekran=turtle.Screen()
ekran.bgcolor("white")
kalem=turtle.Turtle()
kalem.color("blue")
kalem.pensize(20)
kalem.shape("circle")
def basla (x,y):
    kalem.goto(x,y)
    kalem.down()
def ciz (x,y):
    kalem.goto(x,y)
def bitir (x,y):
    kalem.up()
def kirmizi():
    kalem.color("red")
def temizle():
    kalem.clear()
def artir():
    kalem.pensize()
ekran.listen()
ekran.onclick(basla)
kalem.ondrag(ciz)
kalem.onrelease(bitir)
ekran.onkeypress(kirmizi,"k")
ekran.onkeypress(artir,"a")
ekran.onkeypress(temizle,"space")


turtle.done()