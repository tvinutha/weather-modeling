import math

def solve_quadratic(a, b, c):
    d = b**2 - 4*a*c
    if d >= 0:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)
        return (x1, x2)
    else:
        return None

with open("input.txt", "r") as file:
    for line in file:
        a, b, c = map(float, line.strip().split())
        result = solve_quadratic(a, b, c)
        if result:
            print(f"a={a}, b={b}, c={c} → Roots: {result[0]:.2f}, {result[1]:.2f}")
        else:
            print(f"a={a}, b={b}, c={c} → No real roots")