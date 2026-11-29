def find_larger(num1,num2):
    if num1>num2:
        return num1
    elif num2>num1:
        return num2
    else:
        return "equal"

print(find_larger(num1=100,num2=80))