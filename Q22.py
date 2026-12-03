def largest(lst):
    big = lst[0]
    for x in lst:
        if x > big:
            big = x
    return big
 
print("Largest =", largest([23, 89, 12, 56, 90, 34]))
