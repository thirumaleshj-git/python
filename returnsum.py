def calculate_sum(x):
    #if number is less than zero,return invalid
    if x<=0:
        return "invalid"
    else:
        total=0
        for i in range(1,x+1,1):
            total=total+i

        return total

print(calculate_sum(5))
print(calculate_sum(9))
print(calculate_sum(0))


