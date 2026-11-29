
numbers = [12, 24, 25, 36, 18, 15]
x = 6
count = 0
for i in range(0,len(numbers),1):
    if numbers[i] % x == 0:
        count=count+1
print(count)  

 