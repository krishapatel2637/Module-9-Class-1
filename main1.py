from turtle import *
screen = Screen()
screen.setup(700,700)
screen.title("My Pattern")
t = Turtle()
screen.bgcolor("black")
colors = ["red","blue","yellow","green","pink","purple"]
while True:
    for i in range(200):
        t.pencolor(colors[i%6])
        t.width(i/100 + 1)
        t.forward(i)
        t.left(59)
    t.right(239)
    for x in range(200,0,-1):
        t.pencolor("black")
        t.width(i/100 + 7)
        t.forward(i)
        t.right(59)




screen.mainloop()