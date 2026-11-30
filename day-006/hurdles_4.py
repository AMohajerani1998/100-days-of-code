def turn_right():
    turn_left()
    turn_left()
    turn_left()
def return_from_hurdle(moves):
    turn_right()
    for n in range(0, moves):
        move()
    turn_left()
def check_right():
    turn_right()
    return front_is_clear()
def jump():
    turn_left()
    if front_is_clear():
        move()
    else:
        turn_left()
    moves = 1
    while not check_right():
        moves += 1
        turn_left()
        move()
    if front_is_clear():
        move()
        return_from_hurdle(moves)
while not at_goal():
    if front_is_clear():
        move()
    else:
        jump()