numbers=[12,25,8,45,30]
output=" "
for i in range(-1,-len(numbers)-1,-2):
    output=output+(str(numbers[i]))+" "
print(output)