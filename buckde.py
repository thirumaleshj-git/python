def check_number(num):
    # Check whether the number is divisible by 3
    if num % 3 == 0:
        return True
    return False

def find_even(a, b):
    # Search from start (a) to end (b) inclusive
    for i in range(a, b + 1):
        # Skip odd numbers using continue
        if i % 2 != 0:
            continue
            
        # Check if the even number is divisible by 3
        if check_number(i):
            print("Found:", i)
            break

# Get two numbers - start and end
a = int(input())
b = int(input())

# Call the function with both start and end arguments
result = find_even(a, b)
