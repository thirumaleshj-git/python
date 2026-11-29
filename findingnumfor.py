arr=[7,8,9,12,13]
x=int(input("enter an number"))
out=-1
for i in range(0,len(arr),1):
    if(x==arr[i]):
        out=[i]
        break
print(out)