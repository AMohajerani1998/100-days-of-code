# to join a list together we can use the join in the opposite of split:

fruits = ["apple", "peach", "grape"]
print(" ".join(fruits))
veggies = "cucumber, broccoli, greens"
print(veggies.split(", "))

# To know whether an input is something we are looking for:
test_string = "test"
print(test_string.isalpha())
test_string2 = "12"
print(test_string.isdigit())
print(test_string2.isnumeric())
test_string3 = " "
print(test_string3.isspace())
