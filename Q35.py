def sum_product(a, b):
    return a + b, a * b
 
s, p = sum_product(6, 7)
print("Sum     =", s)
print("Product =", p)
print("Returned tuple:", sum_product(6, 7))
