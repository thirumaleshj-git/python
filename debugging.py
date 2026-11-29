import n


def check_number(num):
    if num % 3==0:
        return True
    return False


def check_even(num):
    for i in range(a,n+1):
        if i % 2!= 0:
            continue
            

        if check_number(num):
            print("Found:", i)
            break
        else:
            continue
        


a = int(input())
b = int(input())
result = check_even(b)

