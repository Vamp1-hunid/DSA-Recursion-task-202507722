# Function to calculate factorial using recursion
def fact(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    
    # Recursive case
    return n * fact(n - 1)


# Main program
try:
    num = int(input("Enter a number: "))
    
    # Error handling for negative numbers
    if num < 0:
        print("Error: Factorial is not defined for negative numbers.")
    else:
        result = fact(num)
        print(f"The factorial of {num} is {result}")

except ValueError:
    print("Error: Please enter a valid integer.")