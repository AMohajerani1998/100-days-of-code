tasks = ["clean room", "clean kitchen"]
run = True

def task_operator(job, tasks):
    task_text = ""
    if job == "remove":
        task_text = "remove the task"
    elif job == "done":
        task_text = "mark as done"
    if len(tasks) == 0:
        print("There are no tasks! Please try again!")
    else:
        user_input = input(f"Please enter the number of the task to {task_text}: ")
        task_filter = ["0"]
        num = 0
        for task in tasks:
            num += 1
            print(f"{num}- {task}")
            task_filter.append(f"{num}")
        while user_input == "" or not user_input in task_filter:
            user_input = input(f"Bad input! Please enter a task number to {task_text} or enter 0 to cancel: ")
        user_input = int(user_input)
        task_state = tasks[user_input - 1].find("(done)")
        if not user_input == 0:
            if job == "done":
                if task_state < 0:
                    tasks[user_input - 1] += " (done)"
                    print(f"Success! task marked done:\n"
                          f"{tasks[user_input - 1]}")
                else:
                    print("Task already is done!")
            elif job == "remove":
                if not user_input == 0:
                    print(f"Success! task removed:\n"
                          f"{tasks.pop(user_input-1)}")

def list_operations(bad_input = True or False):
    appended_text = ""
    if bad_input:
        appended_text = "BAD INPUT!"
    return input(f"{appended_text} Please select an operation:\n"
          "1 Add new task\n"
          "2 Remove a task\n"
          "3 Mark a task as done\n"
          "4 List current tasks:\n"
          "0 Turn off\n")
while run:
    operation = list_operations(False)
    operational_filter =["1", "2", "3", "4", "0"]
    while not operation in operational_filter:
        operation = list_operations(True)
    operation = int(operation)
    if operation == 1:
        task = input("Enter the task info or enter 0 to cancel: ")
        while task == "":
            task = input("Bad input! Please enter a new task info or enter 0 to cancel: ")
        if not task == "0" and not task == "cancel":
            tasks.append(f"{task}")
    elif operation == 2:
        task_operator("remove", tasks)
    elif operation == 3:
        task_operator("done", tasks)
    elif operation == 4:
        if len(tasks) == 0:
            print("The task list is empty!")
        else:
            print("Your tasks: ")
            num = 0
            for task in tasks:
                num += 1
                print(f"{num}- {task}")
    elif operation == 0:
        break

