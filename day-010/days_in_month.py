days_per_month = {
    "January": 31,
    "February": 28,
    "March": 31,
    "April": 30,
    "May": 31,
    "June": 30,
    "July": 31,
    "August": 31,
    "September": 30,
    "October": 31,
    "November": 30,
    "December": 31,
}
year_input = input("Enter the year: ")
while year_input == "" or not year_input.isnumeric() or year_input.isspace():
    print("Bad input! Enter the year correctly...")
    year_input = input("Enter the year: ")
year_input = int(year_input)
def leap_year(year, calendar):
    if year%4 == 0:
        if year%100 == 0:
            if year%400 == 0:
                calendar["February"] = 29
                return True
            else:
                return False
        else:
            calendar["February"] = 29
            return True
    else:
        return False
month_input = input("Enter the month: ")
while month_input == "" or not month_input.isnumeric() or month_input.isspace():
    print("Bad input! Enter the month correctly in numbers...")
    month_input = input("Enter the month: ")
while int(month_input) > len(days_per_month):
    print("Bad input! Number of month is out of range of months per year...")
    month_input = input("Enter the month: ")
leap_year(year_input, days_per_month)
month = list(days_per_month.keys())[int(month_input)-1]
days = days_per_month[month]
print(f"in {year_input} the month {month} has {days} days.")