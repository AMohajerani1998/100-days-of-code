def prime_checker(num):
    initial_prime_numbers = [1, 2, 3, 5, 7]
    num = int(num)
    two = num%2
    three = num%3
    five = num%5
    seven = num%7
    if num in initial_prime_numbers:
        return True
    else:
        if two == 0 or three == 0 or five == 0 or seven == 0:
            return False
        else:
            return True

number_input = input("Enter a number: ")
if number_input == "" or not number_input.isdigit():
    print("Bad input! Try again...")
else:
    result = prime_checker(num=number_input)
    if result:
        print(f"{number_input} is a prime number!")
    else:
        print(f"{number_input} is not a prime number...")