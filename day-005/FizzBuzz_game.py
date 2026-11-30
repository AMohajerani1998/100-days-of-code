target = 100
for n in range(0, target+1):
    if n % 3 == 0:
        n = "Fizz"
    elif n % 5 == 0:
        n = "Buzz"
    elif n % 5 == 0 and n % 3 == 0:
        n = "FizzBuzz"
    else:
        pass
    print(n)