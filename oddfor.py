n = [12, 24, 8, 3,5, 30]
sum = 0
for i in range(0, len(n), 1):
    if n[i] % 2 != 0:
        sum = sum + n[i] 
print(sum)


