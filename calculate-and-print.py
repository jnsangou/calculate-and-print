"""
File_NAME: calculate-and-print.py
Author: Jacques Nsangou
Date:20JAN2026
PURPOSE: This program calculates the perimeter of a polygon.
The perimeter is treated as the circumference of a circle
and used to determine the radius of that circle.
"""
def calculate_perimeter_and_radius():

    pi = 3.14159
    sides = {}
    perimeter = 0

    polygon = int(input("Enter the number of sides: "))  # General was for further application on any type of polygon

    for x in range(polygon):
        side_name = input("Enter the name of the side: ")
        value = float(input(f"Enter the length of {side_name}: "))
        sides[side_name] = value
        perimeter += value

    radius = perimeter / (2 * pi)  # derived from the formula: perimeter of a circle = 2 * pi * radius

    print(sides)
    print(f"The perimeter is: {perimeter}")
    print(f"My circle's radius is of length:", format(radius, ".3f"))

if __name__ == "__main__":
    calculate_perimeter_and_radius()