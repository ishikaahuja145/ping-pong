from turtle import Turtle
font = ("Comic Sans", 20, "normal")
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(x= -100,y= 250)
        self.color("white")
        self.hideturtle()
        self.score_1 = 0
        self.score_2 = 0

        self.goto(x=-100, y=250)
        self.write(arg=self.score_1, font=font)
        self.goto(x=100, y=250)
        self.write(arg=self.score_2, font=font)



    def keep_score(self,player):
        if player == 1:
            self.score_1 += 1
        if player == 2:
            self.score_2 += 1

    def show_Score(self):
        self.clear()
        self.goto(x=-100, y=250)
        self.write(arg=self.score_1, font=font)
        self.goto(x=100, y=250)
        self.write(arg=self.score_2, font=font)





