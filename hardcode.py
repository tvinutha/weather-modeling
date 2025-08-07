import math

a = 1
b = -3
c = 2

discriminant = b**2 - 4*a*c

if discriminant >= 0:
    x1 = (-b + math.sqrt(discriminant)) / (2*a)
    x2 = (-b - math.sqrt(discriminant)) / (2*a)
    print("Roots (Weather Event Time):", x1, x2)
else:
    print("No real roots (Weather prediction not possible)")