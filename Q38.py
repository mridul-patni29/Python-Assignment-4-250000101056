x = 100             # global
 
def func():
    x = 5           # local (different variable)
    print("Local x  =", x)
 
func()
print("Global x =", x)
