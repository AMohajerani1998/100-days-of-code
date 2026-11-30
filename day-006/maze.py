def turn_right():
    turn_left()
    turn_left()
    turn_left()
while not at_goal():
    if front_is_clear() and not wall_on_right():
        move()
    if front_is_clear() and wall_on_right():
        move()
    if not front_is_clear() and wall_on_right():
        turn_left()
    if not front_is_clear() and not wall_on_right():
        turn_right()