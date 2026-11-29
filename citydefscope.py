city = "New York"

def my_function():
    # Local Variable
    street = "Broadway"
    print(f"Inside the function, I can see {city} and {street}.")

my_function()

print(f"Outside, I can still see {city}.")
# print(street)  <-- This would cause an ERROR!