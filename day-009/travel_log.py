travel_log = [
    {
        "country": "France",
        "visits": 12,
        "cities": ["Paris", "Lille", "Dijon"]
    },
    {
        "country": "Germany",
        "visits": 5,
        "cities": ["Berlin", "Hamburg"]
    }
]
def add_travel(country, visits, cities):
    new_travel = {
        "country": country,
        "visits": visits,
        "cities": cities
    }
    travel_log.append(new_travel)
    print(f"I've been to {country} {visits} times.\n"
          f"My favourite city was {cities[0]}")

country_input = input("Enter the name of the country: ")
while country_input == "" or country_input.isspace():
    print("Bad input!")
    country_input = input("Enter the name of the country: ")
visits_input = input("Enter the number of visits: ")
while visits_input == "" or visits_input.isspace() or not visits_input.isnumeric():
    print("Bad input!")
    visits_input = input("Enter the number of visits: ")
cities_input = input("Enter the cities visited: ")
while cities_input == "" or cities_input.isspace():
    print("Bad input!")
    cities_input = input("Enter the cities visited: ")
cities_input = cities_input.split(", ")
add_travel(country_input, int(visits_input), cities_input)