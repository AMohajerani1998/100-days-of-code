def add(num1, num2):
    return num1 + num2
def subtract(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def divide(num1, num2):
    return round(num1 / num2, 2)
operations = {
    "+": add,
    "*": multiply,
    "/": divide,
    "-": subtract,
}
def input_check(step, value):
    """
    Input checks based on the step given for the calculator
    """
    query_options = ["y", "n"]
    if step == "number":
        value = value.replace(".", "", 1)
        return not value.isdecimal() or value == "" or value.isspace()
    elif step == "operation":
        return not value in operations
    elif step == "yes_no":
        return not value in query_options
continue_calculation = True
first_num_replace = False
while continue_calculation:
    if first_num_replace:
        first_num_input = result
    else:
        first_num_input = input("Enter the first number: ")
        while input_check("number", first_num_input):
            print("Bad input! Please enter a number.")
            first_num_input = input("Enter the first number: ")
    for key in operations:
        print(key)
    operation_input = input("Pick and operation: ")
    while input_check("operation", operation_input):
        print("Bad input! Please select from the given operations.")
        operation_input = input("+\n-\n*\n/\nPick and operation: ")
    second_num_input = input("Enter the second number: ")
    while input_check("number", second_num_input):
        print("Bad input! Please enter a number.")
        second_num_input = input("Enter the second number: ")
    result = operations[operation_input](float(first_num_input), float(second_num_input))
    print(f"{first_num_input} {operation_input} {second_num_input} = {result}")
    rerun_prompt = input(f"Type 'y' to continue calculating with {result}, or 'n' to quit\n").lower()
    while input_check("yes_no", rerun_prompt):
        print("I didn't understand that, please choose from the given choices.")
        rerun_prompt = input(f"Type 'y' to continue calculating with {result}, or 'n' to quit\n").lower()
    if rerun_prompt == "y":
        continue_calculation = True
        first_num_replace = True
    else:
        continue_calculation = False
