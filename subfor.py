numbers = [12, -5, 8, -10, 30, -2]
count = 0

for i in range(0, len(numbers), 1):
    if numbers[i] < 0:
        count = count + 1

print(count)
