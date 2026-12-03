import student_marks as sm
 
marks = [78, 85, 69, 92, 74]
print("Marks      :", marks)
print("Total      :", sm.total(marks))
print("Average    :", sm.average(marks))
print("Percentage :", sm.percentage(marks), "%")
print("Result     :", sm.grade(sm.percentage(marks)))
