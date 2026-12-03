def count_case(s):
    up = sum(1 for c in s if c.isupper())
    low = sum(1 for c in s if c.islower())
    return up, low
 
u, l = count_case("Hello World From Python")
print("Uppercase =", u)
print("Lowercase =", l)
