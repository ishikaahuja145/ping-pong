from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.width = 20
        self.height = 100
        self.x_pos = 350
        self.y_pos = 0
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.penup()
        self.play = "to be defined"
        self.goto(position)

    def up(self):
        self.settiltangle(90)
        self.setheading(90)

        self.forward(20)
    def down(self):
        self.settiltangle(90)
        self.setheading(270)
        self.forward(20)



