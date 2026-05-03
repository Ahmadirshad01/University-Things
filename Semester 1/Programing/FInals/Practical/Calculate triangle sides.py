def calculate_triangle(side):
  
    perimeter = 3 * side
    
    area = 0.433 * (side ** 2)
    
    return area, perimeter
s = 10
tri_area, tri_perim = calculate_triangle(s)


print(f"Side Length: {s}")
print(f"Area: {tri_area}")
print(f"Perimeter: {tri_perim}")