from turtle import Screen
import paddle
import ball
import time
import scoreboard
screen = Screen()
screen.tracer(0)
screen.setup(width=800, height=600)
screen.bgcolor("coral")
screen.title("pong-game")
screen.listen()
scoreboard = scoreboard.Scoreboard()
left = (-350, 0)
player1 = paddle.Paddle(left)

right = (350, 0)
player2 = paddle.Paddle(right)

ball = ball.Ball()

screen.update()
screen.onkeypress(fun=player1.up, key="w")
screen.onkeypress(fun=player1.down, key="s")
screen.onkeypress(fun=player2.up, key="Up")
screen.onkeypress(fun=player2.down, key="Down")

game_on = True
while game_on:
    time.sleep(0.01)
    ball.move()
    #detect collision with wall
    if ball.ycor() > 276 or ball.ycor() < -276:
        ball.bounce_y()

    #detect collision with r_paddle and l_paddle
    if ball.xcor() >= 330 and ball.distance(player2) < 40 or ball.xcor() >= -330 and ball.distance(player1) < 40:
        ball.bounce_x()
        ball.increase_speed()
    #player 2 missed
    if ball.xcor() > 370:
        ball.reset_ball()
        scoreboard.keep_score(1)
        scoreboard.show_Score()
    #player 1 missed
    if ball.xcor() < -370:
        ball.reset_ball()
        scoreboard.keep_score(2)
        ball.speed = 1
        scoreboard.show_Score()











    screen.update()






screen.exitonclick()