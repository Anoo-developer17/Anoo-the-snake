from data import Snake,Food,Score
from turtle import Screen
import time

screen =  Screen()
screen.setup(600,600)
screen.bgcolor('black')
screen.title('Anoo the snake')
screen.tracer()

snake = Snake()
food = Food()
score_board = Score()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")


game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.0000000000001)
    snake.move()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score_board.increase_score()

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        score_board.game_over()      
        game_is_on = False  

    for segment in snake.segments:
        if segment == snake.head:
            pass
        elif snake.head.distance(segment) < 10:
            game_is_on = False
            score_board.game_over()    
   
        
        

screen.exitonclick()