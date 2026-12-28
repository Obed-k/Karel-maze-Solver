
from stanfordkarel import *

def main():
    # Part 1 Karel starts from starting location and naviagtes to where the food order is located.
    move()
    turn_left()
    turn_left()
    turn_left() # Turn around to face the right direction
    move()
    turn_left()
    move()
    move()
    move()
    move()
    turn_left()
    move()


    #This is where Karel picks up the food order
    pick_beeper()

    #Part 2: Getting karel from the pickup location to the delivery Location
    turn_left()
    turn_left() #Karel turns around
    move()
    turn_left()
    turn_left()
    turn_left() #Karel turns around again
    move()
    move()
    move()
    move()
    move()
    turn_left()
    move()
    move()
    move()
    turn_left()
    move()
    move()
    move()
    move()
    move()
    move()
    move()
    turn_left()
    move()
    move()

    #Karel drops off the food at the delivery location
    put_beeper()

    #Part 3: Karel goes from the delivery location back to homebase
    turn_left()
    turn_left() #Karel turns around
    move()
    move()
    turn_left()
    turn_left()
    turn_left() #karel turns around 
    move()
    move()
    move()
    move()
    move()
    move()
    move()
    turn_left()
    turn_left()
    turn_left() #Karel turns around
    move()
    move()
    move()
    turn_left()
    turn_left()
    turn_left() # Karel turns around
    move()
    turn_left()
    move()
    turn_left()
    move()

    #Allows Karel to face the direction i which it started its route.
    turn_left()
    turn_left()


if __name__ == "__main__":
    run_karel_program("delivery_start")
