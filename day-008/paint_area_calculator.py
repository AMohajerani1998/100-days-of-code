# 1 can of paint = 5 square meters of wall
import math

def paint_calculator(width, height):
    width = int(width)
    height = int(height)
    return math.ceil(width*height/5)

width_input = input("What is the width of the wall? ")
height_input = input("What is the height of the wall? ")
if width_input == "" or height_input == "" or not width_input.isdecimal() or not height_input.isdecimal():
    print("Bad input!")
else:
    paint_cans_needed = paint_calculator(width=width_input, height=height_input)
    print(f"You will need {paint_cans_needed} cans of paint to paint that wall.")