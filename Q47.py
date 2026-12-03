import random
 
random.seed(7)       # fixed seed so output is repeatable
numbers = [random.randint(1, 100) for _ in range(5)]
print("Five random integers:", numbers)
