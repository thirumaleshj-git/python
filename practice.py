#n = int(input("Enter a positive integer: "))
#for i in range(1, n + 1):
    
 #   print(i ** 2)

#Write a Python program that takes a positive integer n as input and prints the following number pattern up to n terms:
#moodle week 2 second sum:5 table even number print
def only_even(a,n):
    for i in range(2,a+1,+2):
        value=i*n
        print(value)

only_even(a=20,n=5)