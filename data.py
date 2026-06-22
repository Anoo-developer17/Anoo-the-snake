from turtle import Turtle
import random
# SNAKE CLASS 

positions = [(0,0),(-20,0),(-40,0)]
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
colors = ['blue','red','yellow']
rand_col = random.choice(colors)


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for i in positions:
            self.add_seg(i)
        
    def add_seg(self,position):
        t = Turtle(shape='circle')
        t.penup()
        t.speed(10)
        t.speed('fastest')
        t.color(rand_col)
        t.goto(position)
        self.segments.append(t)

    def extend(self):
        self.add_seg(self.segments[-1].position())

    def move(self):
        for seg in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg - 1].xcor()
            new_y = self.segments[seg - 1].ycor()
            self.segments[seg].goto(new_x,new_y)
        self.head.forward(20)
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

# FOOD CLASS

import random

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.penup()
        self.shapesize(0.5,0.5)
        self.speed('fastest')
        self.color('blue')
        self.refresh()

    def refresh(self):
        rand_x = random.randint(-280,280)
        rand_y = random.randint(-280,280)
        self.goto(rand_x,rand_y)


# SCORE BOARD

ALIGNMENT  = 'center'
FONT = ('Arial',15,'normal')

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.goto(0,272)
        self.color('white')
        self.hideturtle()
        self.update()

    def update(self):
        self.write(f'score : {self.score}',align=ALIGNMENT,font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write(f'GAME OVER',align=ALIGNMENT,font=FONT)
        
    def increase_score(self):
        self.clear()
        self.score += 1
        self.update()
