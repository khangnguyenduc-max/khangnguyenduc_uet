def is_right_triangle(a, b, c):
    a,b,c = sorted([a,b,c])
    return a > 0 and a*a + b*b == c*c
