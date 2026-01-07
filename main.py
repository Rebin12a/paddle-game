from turtle import Screen
from paddle import FirstPaddle
from ball import Ball
from scorebprd import ScoreBord

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)
screen.listen()


r_p = FirstPaddle((350, 0))


l_p = FirstPaddle((-350, 0), is_ai=True)

ball = Ball()
sb = ScoreBord()


screen.onkeypress(r_p.start_up, "Up")
screen.onkeyrelease(r_p.stop_up, "Up")
screen.onkeypress(r_p.start_down, "Down")
screen.onkeyrelease(r_p.stop_down, "Down")

def game_loop():
    screen.update()

    r_p.update()
    l_p.ai_update(ball)
    ball.move()


    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.bounce_y()


    if (
            ball.x_move > 0
            and ball.distance(r_p) < 50
            and ball.xcor() > 330
    ):
        ball.setx(330)
        ball.bounce_x()


    if (
            ball.x_move < 0
            and ball.distance(l_p) < 50
            and ball.xcor() < -330
    ):
        ball.setx(-330)
        ball.bounce_x()


    if ball.xcor() > 390:
        sb.l_point()
        ball.reset_position()

    if ball.xcor() < -390:
        sb.r_point()
        ball.reset_position()

    screen.ontimer(game_loop, 16)  # ~60 FPS

game_loop()
screen.exitonclick()

