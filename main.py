from turtle import *
screen = Screen()
screen.setup(600,600)
screen.title("My Project")
t = Turtle()
for i in range(3):
    t.forward(200)
    t.left(120)

screen.mainloop()