n=int(input("enter the number"))
if n>20:
    print("invalid")
for i in range(1,20+1,1):
    if i==n:
        break
    print(i)

