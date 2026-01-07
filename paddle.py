from turtle import Turtle

class FirstPaddle(Turtle):
    def __init__(self, position, is_ai=False):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)

        self.speed_value = 20
        self.is_ai = is_ai


        self.move_up_active = False
        self.move_down_active = False


    def update(self):
        if not self.is_ai:
            if self.move_up_active and self.ycor() < 250:
                self.sety(self.ycor() + self.speed_value)
            if self.move_down_active and self.ycor() > -250:
                self.sety(self.ycor() - self.speed_value)

    def start_up(self):
        self.move_up_active = True

    def stop_up(self):
        self.move_up_active = False

    def start_down(self):
        self.move_down_active = True

    def stop_down(self):
        self.move_down_active = False


    def ai_update(self, ball):
        if not self.is_ai:
            return


        ai_speed = 8

        if ball.ycor() > self.ycor() + 10 and self.ycor() < 250:
            self.sety(self.ycor() + ai_speed)
        elif ball.ycor() < self.ycor() - 10 and self.ycor() > -250:
            self.sety(self.ycor() - ai_speed)
