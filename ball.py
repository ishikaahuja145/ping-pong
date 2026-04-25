from turtle import Turtle
import math
import time


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("medium turquoise")
        self.penup()
        self.collision = False
        self.x_move = 10
        self.y_move = 20
        self.speed = 1

    def move(self):
        time.sleep(0.1)
        x_cor = self.xcor() + self.x_move
        y_cor = self.ycor() + self.y_move
        self.goto(x_cor, y_cor)


    def bounce_x(self):
        self.x_move *= -1



    def bounce_y(self):
        self.y_move *= -1

    def reset_ball(self):
        self.goto(0, 0)
        self.bounce_x()
        self.bounce_y()

    def increase_speed(self):
        print(self.speed)
        if self.speed == 10:
            self.speed = 0
        elif self.speed == 0:
            pass
        else:
            self.speed += 1