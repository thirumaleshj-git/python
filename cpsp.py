c=int(input("the cost price is"))
s=int(input("the selling price"))
if c<0 or s<0:
    print("invalid")
elif c>s:
    print("loss")
elif c<s:
    print("profit")
elif c==s:
    print("nolossnoprofit")