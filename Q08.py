import math
a, b = 12, 18
gcd = math.gcd(a, b)
lcm = (a * b) // gcd
print("GCD of", a, "and", b, "=", gcd)
print("LCM of", a, "and", b, "=", lcm)
print("math.lcm() =", math.lcm(a, b))
