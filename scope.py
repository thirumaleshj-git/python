#a =20
#def calculate_square(x):
    #result = 0
   # print("The value before square:", x)
    #x = x * x
   # print("Latest value inside function:", x)
   # return x


#print(a)
#print("Value outside function:",x)

a = 20

def calculate_square(x):
    result = 0
    print("The value before square: ", x)
    x = x * x
    print("Latest value inside function: ", x)
    return x

print("Global variable a:", a)


result_outside = calculate_square(a)


print("Value outside function: ", result_outside)
