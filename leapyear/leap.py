year1 = int(input("Enter first year: "))
year2 = int(input("Enter second year: "))
year3 = int(input("Enter third year: "))
	
for year in [year1, year2, year3]:
    if year % 400 == 0:
        print(f"{year} is a Leap year")
    elif year % 100 == 0:
        print(f"{year} is Not a leap year")
    elif year % 4 == 0:
	    print(f"{year} is a Leap year")
# else:
#         print(f"{year} is Not a leap year")
