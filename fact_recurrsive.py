def factorial_recursive(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    else:
    # Recursive case
        return n * factorial_recursive(n - 1)

# Example
print(factorial_recursive(5))  # Output: 120
