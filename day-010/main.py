# outputs in functions:
def format_name(f_name, l_name):
    if f_name == "" or l_name == "":
        return "You didn't enter valid inputs"
    title_name = f_name.title() + " " + l_name.title()
    return title_name
    # or: print(title_name)

print(format_name(input("What is your first name? "), input("What is your last name? ")))

