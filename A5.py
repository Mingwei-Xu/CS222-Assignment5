def fahrenheit_to_celsius(fahrenheit):
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("Fahrenheit temperature must be a number (int or float).")
        
    celsius = (fahrenheit - 32) * 5.0 / 9.0
    return celsius


def fibonacci(n):
    if not isinstance(n, int):
        raise TypeError("The index n must be an integer.")
    
    if n < 0:
        raise ValueError("The index n cannot be negative.")
        
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b