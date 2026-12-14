import random
messages = {
    "high difficult": "That's high! Guess again... ",
    "low difficult": "That's low! Guess again... ",
    "too high": "That's too high! Guess again... ",
    "too low": "That's too low! Guess again... ",
    "high": "That's a bit high. Guess again... ",
    "low": "That's a bit low. Guess again... ",
    "correct": "Correct! You won!",
    "game over": "You are out of chances. Game over... ",
    "bad": "Bad input! Please guess a number within 0-100 ",
    "bad difficulty": "Bad input! Please choose from one of the options. '1' for Hard, '2' for Easy "
}
difficulties = {"1": 4, "2": 10}

def check_input(user_input, input_type):
    if not user_input.isdigit():
        return False
    else:
        if input_type == "difficulty":
            if not user_input in difficulties:
                return False
            else:
                return True
        elif input_type == "guess":
            if not 0 <= int(user_input) <= 100:
                return False
            else:
                return True


def difficulty_selection():
    difficulty_input = input("Choose the difficulty. Enter '1' for Hard or '2' for Easy: ").strip()
    difficulty_input_check = check_input(difficulty_input, "difficulty")
    while not difficulty_input_check and not difficulty_input in difficulties:
        difficulty_input = input(messages["bad difficulty"]).strip()
        difficulty_input_check = check_input(difficulty_input, "difficulty")
    print(f"You have {difficulties[difficulty_input]} chances.")
    return difficulty_input

def make_a_guess():
    user_input = input("Make a guess: ").strip()
    user_input_check = check_input(user_input, "guess")
    while not user_input_check:
        user_input = input(messages["bad"]).strip()
        user_input_check = check_input(user_input, "guess")
    return user_input

def check_answer(user_guess, random_number, chances, difficulty):
    distance = int(random_number) - int(user_guess)
    difficulty = int(difficulty)
    if difficulty == 1:
        if distance > 0:
            chances -= 1
            if chances > 0:
                print(messages["low difficult"])
            if chances > 0:
                 print(f"{chances} chances remaining.")
            return [False, chances]
        elif distance < 0:
            chances -= 1
            if chances > 0:
                print(messages["high difficult"])
            if chances > 0:
                 print(f"{chances} chances remaining.")
            return [False, chances]
        else:
            print(messages["correct"])
            return [True]
    else:
        if distance > 0:
            chances -= 1
            if distance > 10 and chances > 0:
                print(messages["too low"])
            elif 0 < distance <= 10 and chances > 0:
                print(messages["low"])
            if chances > 0:
                 print(f"{chances} chances remaining.")
            return [False, chances]
        elif distance < 0:
            chances -= 1
            if distance < -10 and chances > 0:
                print(messages["too high"])
            elif (-10 <= distance < 0) and chances > 0:
                print(messages["high"])
            if chances > 0:
                 print(f"{chances} chances remaining.")
            return [False, chances]
        else:
            print(messages["correct"])
            return [True]
def ask_for_rerun():
    rerun_input = input("Do you want to play again? send '1' to go again, otherwise enter anything to finish. ").strip()
    if rerun_input == "1":
        return True
    else:
        return False

def game():
    RANDOM_NUMBER = random.randint(0, 100)
    game_continue = True
    print("""Welcome to the Number Guessing Game.
    I'm thinking of a number between 0 and 100""")
    difficulty_input = difficulty_selection()
    chances = difficulties[difficulty_input]
    while chances > 0 and game_continue:
        user_input = make_a_guess()
        answer_check = check_answer(user_input, RANDOM_NUMBER, chances, difficulty_input)
        answer_correct = answer_check[0]
        if answer_correct:
            rerun = ask_for_rerun()
            if rerun:
                game()
            game_continue = False
        else:
            chances = answer_check[1]
            if chances == 0:
                print(messages["game over"] + f"The answer was: {RANDOM_NUMBER}")
                rerun = ask_for_rerun()
                if rerun:
                    game()
                game_continue = False
game()


