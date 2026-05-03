def calculate_circle(radius):
    pi = 3.14159
    area = pi * (radius ** 2)
    circumference = 2 * pi * radius
    return area, circumference
r = 5
calc_area, calc_circ = calculate_circle(r)
print(f"Radius: {r}")
print(f"Area: {calc_area}")
print(f"Circumference: {calc_circ}")