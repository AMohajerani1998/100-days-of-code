import random

# wordlist
word_list = [
    "apple", "river", "garden", "window", "pencil", "guitar", "planet", "bridge",
    "forest", "castle", "dragon", "monkey", "turtle", "rabbit", "camel", "baboon",
    "kitchen", "journey", "mountain", "elephant", "umbrella", "notebook", "teacher",
    "library", "picture", "weather", "village", "balloon", "coffee", "pillow",
    "button", "kitten", "summer", "winter", "autumn", "network", "language",
    "grammar", "syllable", "alphabet", "sentence", "dialect", "vowel", "phrase",
    "lantern", "harbor", "compass", "blanket", "rainbow", "treasure",
]
# Word choice and answer key:
random_word = random.choice(word_list)
answer_key = []
player_field = []
wrong_guesses = []
for letter_pos in range(0, len(random_word)):
    answer_key.append(random_word[letter_pos])
    player_field.append("_")
letters_left = len(random_word)
# Answer check function:
def check_guess(player_guess, answer):
    if player_guess in answer:
        return True
    else:
        return False

# Game:
chances = 6
print(f"Welcome to Hang Man! You have {chances} chances to guess the word...")
while chances > 0 and letters_left > 0:
    print(" ".join(player_field))
    guess = input("Guess a letter: ").lower()
    if 1 > len(guess) or 1 < len(guess) or not guess.isdigit():
        print("Bad input! Try again!")
    else:
        result = check_guess(guess, answer_key)
        if guess in player_field:
            print("You already guessed that! try again...")
        else:
            if result:
                for letter_pos in range(0, len(answer_key)):
                    if answer_key[letter_pos] == guess:
                        player_field[letter_pos] = guess
                        letters_left -= 1
                if letters_left == 0:
                    print(f"You won! Answer: {random_word}")
            else:
                if guess in wrong_guesses:
                    print("You already guessed that one! Try again...")
                else:
                    wrong_guesses.append(guess)
                    chances -= 1
                    if chances == 0:
                        print("You lost!")
                        print(f"The correct word: {random_word}")
                    else:
                        print(f"Wrong! Guess again...\n"
                              f"Chances left: {chances}")