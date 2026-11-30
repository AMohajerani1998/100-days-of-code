# For loops:
fruits = ["apple", "pear", "grapes", "peach"]

for fruit in fruits:
    print(fruit)
    print(f"{fruit} pie")

# We can use the range() to get the index of a list instead of value:
for n in range(0, len(fruits)):
    print(f"{fruits[n]} with range")
