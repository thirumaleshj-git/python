
student1 = [85, 78, 92, 60, 88]
student2 = [80, 82, 90, 75, 88]
sum1 = 0
sum2 = 0
eq = 0
for i in range(5):
    if student1[i] > student2[i]:
        sum1 = sum1 + 1
    elif student1[i] == student2[i]:
        eq = eq + 1
    else:
        sum2 = sum2+1
       

print("Student 1 scored higher in", sum1 ,"subjects.")
print("Student 2  scored higher in", sum2 ,"subjects.")
print("Both students scored the same", eq ,"subjects.")

