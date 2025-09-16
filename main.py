import time
from turtle import Screen, Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()
cars = car_manager.all_cars

screen.listen()
screen.onkeypress(player.move, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.go_up()

    # Detect collision with cars
    for car in cars:
        if player.distance(car) < 20:
            game_is_on = False
            scoreboard.game_over()

    # Detect player reaches end of the screen
    if player.ycor() > player.finish:
        scoreboard.add_level()
        player.next_level()
        car_manager.car_speed += car_manager.next_level_speed

screen.exitonclick()