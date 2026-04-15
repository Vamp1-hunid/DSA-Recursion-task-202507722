
# Function to calculate Fibonacci using recursion
def fib(n):
    # Base cases
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    # Recursive case
    return fib(n - 1) + fib(n - 2)


# Main program
try:
    num = int(input("Enter a number: "))
    
    # Error handling
    if num < 0:
        print("Error: Fibonacci is not defined for negative numbers.")
    else:
        result = fib(num)
        print(f"The Fibonacci value at position {num} is {result}")

except ValueError:
    print("Error: Please enter a valid integer.")
