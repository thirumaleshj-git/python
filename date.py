date=int(input("enter an date\n"))
if date<1 or date>7:
   print("invalid")
else:
     if date==1:
      print("monday")
     elif date==2:
      print("tuesday")
     elif date==3:
      print("wednesday")
     elif date==4:
      print("thursday")
     elif date==5:
      print("friday")
     elif date==6:
      print("saturday")
     else:
          print("sunday")