import random

letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "?", ";"]
numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
password = ""
total_letters = int(input("How many letters would you like in your password?\n"))
total_symbols = int(input("How many symbols would you like?\n"))
total_numbers = int(input("How many numbers would you like?\n"))
total = total_symbols + total_numbers + total_letters
password_letters = []
password_numbers = []
password_symbols = []
for n in range(0, total_letters):
    password_letters.append(letters[random.randint(0, (len(letters) - 1))])
for n in range(0, total_numbers):
    password_numbers.append(numbers[random.randint(0, len(numbers)-1)])
for n in range(0, total_symbols):
    password_symbols.append(symbols[random.randint(0, len(symbols)-1)])
password_raw = password_letters + password_numbers + password_symbols
for n in range(0, total):
    rand_index = random.randint(0, len(password_raw)-1)
    #password += password_raw[rand_index]
    #password_raw.remove(password_raw[rand_index])
    password += password_raw.pop(rand_index)
print(f"Your password: {password}")