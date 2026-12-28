# p01_phase02.py

from stanfordkarel import *


def main():
    # Phase 2: Dynamic Maze
    # Karel does not know the full path ahead of time.
    # Use conditionals and while loops to help Karel search the maze.

    find_order()
    pick_beeper()

    find_delivery_location()
    put_beeper()

    return_to_homebase()




def find_order():
    #Use a while loop to keep moving until Karel finds the food order.
    while True:
        #Checks conditions and ask the question if Karel has arrived
        if beepers_present():
            break 
        #If Karel has arrived and found the order the loops stops.
        #If karel has not arrived, Karel takes one step using the left-side wall rule:
        #Karel should attempt to turn left first which could ensure he touches every reachable corner
        if left_is_clear():
            turn_left()
            move()
        #If karel turns left but its block, karel attempts to go straight
        elif front_is_clear():
            move()
        #If going straight is blocked, Karel attempts to go right. 
        elif right_is_clear():
            turn_right()
            move()
        #If karel is blocked in all 3 directions, karel will turn aroud and go back the way it came
        else:
            turn_around()
            move()


def find_delivery_location():
    #Use a while loop to keep moving until Karel reaches the delivery location.
    #Same method as the find_order function but this time Karel is trying to find the delivery location
    #The Delivery location is a green corner
    while True:
        if corner_color_is(GREEN):
            break #If Karel arrives the delivery location (Green corner) the loop stops
        if left_is_clear():
            turn_left()
            move()
        elif front_is_clear():
            move()
        elif right_is_clear():
            turn_right()
            move()
        else:
            turn_around()
            move()


def return_to_homebase():
    # Used a while loop to keep moving until Karel is back at the orange starting corner.
    #Used the same wall method but is trying to find the orange corner
    #The orange corner marks the oringinal location which karel started from.
    while True:
        if corner_color_is(ORANGE):
            break
        if left_is_clear():
            turn_left()
            move()
        elif front_is_clear():
            move()
        elif right_is_clear():
            turn_right()
            move()
        else:
            turn_around()
            move()

            
def turn_right():
    #3 left turns = turning right
    turn_left()
    turn_left()
    turn_left()


def turn_around():
    #Two left turns = turning 180 degress around 
    turn_left()
    turn_left()


if __name__ == "__main__":
    run_karel_program("delivery_dynamic_01")