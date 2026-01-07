from turtle import Turtle

class ScoreBord(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 260)

        self.l_score = 0
        self.r_score = 0

        self.update_score()

    def update_score(self):
        self.clear()
        self.write(
            f"{self.l_score}    {self.r_score}",
            align="center",
            font=("Courier", 28, "bold")
        )

    def l_point(self):
        self.l_score += 1
        self.update_score()

    def r_point(self):
        self.r_score += 1
        self.update_score()
