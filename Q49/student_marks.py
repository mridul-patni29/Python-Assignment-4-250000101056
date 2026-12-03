def total(marks):
    return sum(marks)
 
def average(marks):
    return sum(marks) / len(marks)
 
def percentage(marks, max_marks=100):
    return total(marks) / (len(marks) * max_marks) * 100
 
def grade(p):
    if p >= 75:
        return "Distinction"
    elif p >= 60:
        return "First Class"
    elif p >= 40:
        return "Pass"
    return "Fail"

