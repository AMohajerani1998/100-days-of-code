enemies = 1

def increase_enemies():
    enemies = 2
    print(f"number of enemies inside the function: {enemies}")

increase_enemies()
print(f"number of enemies outside the function: {enemies}")

# Local Scope
def students_in_class():
    students = 2
    print(students)

students_in_class()

# print(students)
# The variable is local and has a local scope so it will not get printed outside the function where it was set

# Global Scope
exams = 5
def exam_count():
    exams = 2
    print(exams)
print(exams)

# If the variable is set globally it can be still called outside the function and even if it's still set inside the function, it won't affect the global variable

def work():
    def worker_count():
        workers = 4
        print(f"number of workers: {workers}")
    worker_count()
# worker_count()
# Even if a function is set inside another function, it counts as a local scope so it cannot be called outside the scope

worker_experience = 1
areas = ["office", "front desk", "group management"]
if worker_experience < 3:
    new_area = areas[0]
print(new_area)
# In if and while clauses the variables can be set globally unless they are set in a new function and then it has to be called within that same scope


# Changing a global variable locally:
pencils = 1
def increase_pencils():
    global pencils
    pencils +=3
increase_pencils()
print(f"New number of pencils: {pencils}")
# By adding the global variable the way seen here, we can call a global variable locally to be able to modify it on a global scope but from a local one
# This method is not recommended since a project could take days and by using the global to call a variable and modify it we may break the code and not know the reason
# Another way to change a global variable:

papers = 4
def increase_papers():
    return papers + 2
papers = increase_papers()
print(papers)

# Global constants
PI = 3.14
URL = "https://www.goggle.com"
# we set global constants in all caps so that later on in the code when we call by looking at it being all caps we know that we are not to modify them and they should always be the same
