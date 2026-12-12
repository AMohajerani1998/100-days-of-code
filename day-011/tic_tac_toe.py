messages = {
    "bad": "Bad input! Select correctly from the given columns and rows. Which field to mark? ",
    "filled": "That field is already filled! Select correctly from the given columns and rows. Which field to mark? "
}
marks = {
    "1": "[X]",
    "2": "[0]"
}
def print_error(err_type):
    return input(messages[err_type])
row_names = ["A", "B", "C"]
def win_conditions_check(field):
    win_conditions = []
    mini_win_conditions = []
    mini_win_conditions2 = []
    mini_win_conditions3 = []
    mini_win_conditions4 = []
    r = -1
    c = 3
    for i in range (3):
        mini_win_conditions3.append([i, i])
        c-=1
        r+=1
        mini_win_conditions4.append([r, c])
        for n in range (3):
            mini_win_conditions.append([i, n])
            mini_win_conditions2.append([n, i])
        win_conditions.append(mini_win_conditions)
        mini_win_conditions = []
        win_conditions.append(mini_win_conditions2)
        mini_win_conditions2 = []
    win_conditions.append(mini_win_conditions3)
    win_conditions.append(mini_win_conditions4)

    for i in range (len(win_conditions)):
        win1 = 3
        win2 = 3
        for n in range (3):
            row = int(win_conditions[i][n][0])
            column = int(win_conditions[i][n][1])
            if not field[row][column] == "[X]":
                win1 -=1
            if not field[row][column] == "[0]":
                win2 -=1
        if win1 == 3 or win2 == 3:
            return [True, "Won"]
        else:
            win1 = 3
            win2 = 3
    full_fields = 0
    for i in range (3):
        for n in range (3):
            if not field[i][n] == "[ ]":
                full_fields +=1
    if full_fields == 9:
        return [True, "Draw"]
    else:
        return [False]

def input_check(input_field, board):
    input_list = []
    column_numbers = ["1", "2", "3"]
    for letter in input_field:
        input_list.append(letter)
    if not len(input_list) <= 1 and len(input_list) == 2 and input_list[0] in row_names and input_list[1] in column_numbers:
        input_is_empty = board[row_names.index(input_list[0])][int(input_list[1])-1]
        if input_is_empty == "[ ]":
            return [True]
        else:
            return [False, "filled"]
    else:
        return [False, "bad"]
def print_board(board):
    print("   1  2  3")
    for _ in range(3):
        print(row_names[_] + " " + " ".join(board[_]))
def game_start():
    play_field = [["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"]]
    rounds = 0
    game_ongoing = True
    print_board(play_field)
    while game_ongoing:
        rounds += 1
        player_turn = rounds % 2
        if player_turn == 0:
            player_turn = 2
        mark_input = input("Which field to mark? ")
        input_check_result = input_check(mark_input, play_field)
        while not input_check_result[0]:
            mark_input = print_error(input_check_result[1])
            input_check_result = input_check(mark_input, play_field)
        field_to_fill = []
        for letter in mark_input:
            field_to_fill.append(letter)
        row_index = row_names.index(field_to_fill[0])
        column_index = int(field_to_fill[1]) - 1
        play_field[row_index][column_index] = marks[str(player_turn)]
        print_board(play_field)
        win_check = win_conditions_check(play_field)
        if win_check[0]:
            if win_check[1] == "Won":
                print(f"Player {player_turn} won!")
            else:
                print("It's a draw!")
            restart_prompt = input("Do you want to start again? send 'y' to go again and n to finish. ").lower()
            if restart_prompt == "y":
                play_field = [["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"]]
                rounds = 0
            else:
                game_ongoing = False

game_start()