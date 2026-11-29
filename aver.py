n = int(input("Enter N: "))
i = n
sum = 0

while n <= 0:
    print("Invalid input!")
    n = int(input("Enter N: "))

for i in range(1 , n+ 1, 1):
    a = int(input("Enter value:"))
    sum = sum + a
average = sum/n
print("Average of the given ", n , "numbers is: ", average)