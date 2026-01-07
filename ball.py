from turtle import Turtle
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.speed(0)

        self.base_speed = 6
        self.x_move = self.base_speed
        self.y_move = self.base_speed
        self.speed_multiplier = 1.09

    def move(self):
        self.goto(self.xcor() + self.x_move, self.ycor() + self.y_move)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.x_move *= self.speed_multiplier
        self.y_move *= self.speed_multiplier

    def reset_position(self):
        self.goto(0, 0)
        self.x_move = self.base_speed * random.choice([-1, 1])
        self.y_move = self.base_speed * random.choice([-1, 1])
