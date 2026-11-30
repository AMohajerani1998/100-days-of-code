# For loops:
fruits = ["apple", "pear", "grapes", "peach"]

for fruit in fruits:
    print(fruit)
    print(f"{fruit} pie")

# Range: the range function goes through numbers up to the number before the last number indicated
for n in range(0, 5):
    print(n)
# We can also set step in it for it to jump numbers:
for n in range(0, 10, 2):
    print(n)

# We can use the range() to get the index of a list instead of value:
for n in range(0, len(fruits)):
    print(f"{fruits[n]} with range")

# Difference between pop and remove methods on lists:
# pop() returns the value and remove() doesn't, and for pop the index is given but for remove, it requires the value
# Use pop when you know where and item is, and you are going to need the value before deleting it
# Use remove when you know what an item is and don't care about its position
print(fruits.pop(0))
fruits.remove("peach")
print(fruits)