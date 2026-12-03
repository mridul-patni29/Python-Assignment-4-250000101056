def show():
    x = 10          # local variable
    print("Inside function, x =", x)
 
show()
try:
    print(x)
except NameError as e:
    print("Outside function ->", e)
