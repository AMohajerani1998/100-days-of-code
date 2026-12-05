# outputs in functions:
def format_name(f_name, l_name):
    """
    Take first name and last name and format it into title case.
    """
    if f_name == "" or l_name == "":
        return "You didn't enter valid inputs"
    title_name = f_name.title() + " " + l_name.title()
    return title_name
    # or: print(title_name)

print(format_name(input("What is your first name? "), input("What is your last name? ")))
# dictionary methods:
# Getting a list of keys or values in a dictionary:
test_dict = {"Ash": 20, "Max": 23, "Tom": 24, "John": 30}
print(list(test_dict.keys()))
print(list(test_dict.values()))

# popping a key from a dictionary
print(test_dict.pop("Ash"))

# copying a dictionary into another one:
test_dict2 = test_dict.copy()
print(test_dict2)

# deleting a key from a dictionary without returning the value:
del test_dict2["Max"]
print(test_dict2)

# sum or max of a values in a dictionary:
print(sum(test_dict.values()))
print(max(test_dict.values()))

# Boolean returning if a key is in a dict:
print("Max" in test_dict)

# Updating multiple key values in a dictionary:
test_dict.update({"Ash": 27, "Tom": 20})
print(test_dict)