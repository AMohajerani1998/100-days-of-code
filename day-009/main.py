# Dictionaries:
programming_dictionary = {"Bug": "An error in a program that prevents the program from running as expected",
                          "Function": "A piece of code that you can easily call over and over again",}

print(programming_dictionary["Bug"])

# Adding new items to dictionary:
programming_dictionary["Loop"] = "The action of doing something over and over again"
print(programming_dictionary)

# Clearing a dictionary:
programming_dictionary.clear()
# Or: programming_dictionary = {}
print(programming_dictionary)

test_dictionary = {"key 1": "value 1", "key 2": "value 2"}
test_dictionary["key 2"] = "new value 2"
print(test_dictionary["key 2"])

# Looping through a dictionary:
for key in test_dictionary:
    print(key)
    print(test_dictionary[key])

# Nesting lists and dictionaries:
test_dictionary2 = {"key 1": ["value 1.1", "value 1.2", "value 1.3"]}
print(test_dictionary2["key 1"])

test_dictionary3 = {"key 1": {"sub key 1": "sub value 1", "sub key 2": "sub value 2"}}
print(test_dictionary3)

test_list = ["item 1", {"key 1.1": "value 1.1"}]

