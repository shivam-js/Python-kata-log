# Recursive function for finding factorial of a number--------

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial( n - 1 )

n = int(input("Enter the number to find its factorial: "))