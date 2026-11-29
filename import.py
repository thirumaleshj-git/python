n = 10 
l1 = []  

while n != 0: 
    num = int(input("Enter a number: ")) 
    if num <= 0: 
        break 
    l1.append(num) 
    n = n - 1 

if len(l1) != 0: 
    for i in range(0, len(l1), 1): 
        print(f"you entered:{l1[i]}")
