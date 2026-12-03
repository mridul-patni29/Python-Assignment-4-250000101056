def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c
 
print("Greatest of 12, 45, 31 =", greatest(12, 45, 31))
