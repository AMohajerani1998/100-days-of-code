# Functions with values:
def greet():
    print("Hello!")
    print("How are you?")
greet()
def greet_with_name(name):
    print(f"Hello {name}")
    print(f"How are you doing {name}?")
greet_with_name("Ash")

# Functions with multiple arguments
def greet_with(name, location):
    print(f"Hello {name}")
    print(f"How's the weather in {location}?")
greet_with("Ash", "Verona")

# Positional arguments:
greet_with(location="Verona", name="Ash")

# Math module can be used to get the ceiling or floor of a calculation:
import math
print(math.ceil(3/4))
print(math.floor(20/3))