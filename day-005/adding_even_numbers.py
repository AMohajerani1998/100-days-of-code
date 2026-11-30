target = int(input("Enter a number between 0 to 1000"))
total = 0
if target > 1000:
    print ("Bad input! Please try again...")
else:
    for n in range(0, target+1, 2):
        total += n
print(total)