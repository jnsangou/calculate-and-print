"""
Calculate and Print

This program calculates the perimeter of a polygon.
The perimeter is treated as the circumference of a circle
and used to determine the radius of that circle.
"""
def main():
    sides = {}
    perimeter = 0
    pi = 3.14159
    sides = {}
    perimeter = 0

    polygon = int(input("Enter the number of sides: "))

    for x in range(polygon):
        side_name = input("Enter the name of the side: ")
        value = float(input(f"Enter the length of {side_name}: "))
        sides[side_name] = value
        perimeter += value

    radius = perimeter / (2 * pi)

    print(sides)
    print(f"The perimeter is: {perimeter}")
    print(f"My circle's radius is of length:", format(radius, ".5f"))

if __name__ == "__main__":
    main()