def caesar_cipher(operation, string, shift):
    alphabets = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    shift = int(shift)
    result_string = ""
    if operation == "decode":
        shift *= -1
    for alpha in string:
        if alpha not in alphabets:
            result_string += alpha
        else:
            position = alphabets.index(alpha)
            position+=shift
            if position > len(alphabets) or position < 0:
                position%=len(alphabets)
            result_string += alphabets[position]
    return result_string
script_run = True
while script_run:
    operation_input = input("Type \"encode\" to encrypt or \"decode\" to decrypt...\n").lower()
    while operation_input == "" and operation_input != "encode" and operation_input != "decode":
        print("Bad input! Please try again...")
        operation_input = input("Type \"encode\" to encrypt or \"decode\" to decrypt...\n").lower()

    input_string = input("Enter the message:\n").lower()
    while input_string == "" or  input_string.isspace():
        print("Bad input! Please write the message")
        input_string = input("Enter the message:\n").lower()

    input_shift = input("Enter the shift number:\n")
    while not input_shift.isdecimal():
        print("Bad input! Please use numbers as shift number...")
        input_shift = input("Enter the shift number:\n")

    result = caesar_cipher(operation=operation_input, string=input_string, shift=input_shift)
    print(result)
    rerun = input("To go again, type 1, otherwise enter anything else to exit:\n").lower()
    if not rerun == "1":
        script_run = False
        print("Goodbye!")