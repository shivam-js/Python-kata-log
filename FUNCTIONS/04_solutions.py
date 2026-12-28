import math

def circle(r):
    area = math.pi * r ** 2
    circumference = 2 * math.pi * r
    return area, circumference

a, c = circle(7)

print("Area: ", a, "Circumference: ", c)

# -------------------
# WITH ROUND FN:

# import math

# def circle(r):
#     area = math.pi * r ** 2
#     circumference = 2 * math.pi * r
#     return round(area,3), round(circumference,3)

# a, c = circle(7)

# print("Area: ", a, "Circumference: ", c)