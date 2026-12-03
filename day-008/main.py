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