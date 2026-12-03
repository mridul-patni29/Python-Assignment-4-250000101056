def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
 
for n in (2, 15, 17, 20, 23):
    print(n, "->", "Prime" if is_prime(n) else "Not prime")
