import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y

def power(base, exponent):
    return base ** exponent

def square_root(x):
    if x < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return math.sqrt(x)

def sine(x):
    return math.sin(math.radians(x))

def cosine(x):
    return math.cos(math.radians(x))

def tangent(x):
    return math.tan(math.radians(x))

def log10(x):
    if x <= 0:
        raise ValueError("Cannot calculate log of non-positive number")
    return math.log10(x)

def ln(x):
    if x <= 0:
        raise ValueError("Cannot calculate natural log of non-positive number")
    return math.log(x)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(int(n))

def calculator():
    print("Scientific Calculator")
    print("Operations available:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Square Root (√)")
    print("7. Sine (sin)")
    print("8. Cosine (cos)")
    print("9. Tangent (tan)")
    print("10. Log base 10 (log)")
    print("11. Natural Log (ln)")
    print("12. Factorial (!)")
    print("q. Quit")
    
    while True:
        choice = input("\nEnter operation (1-12 or q to quit): ").strip()
        
        if choice.lower() == 'q':
            print("Goodbye!")
            break
        
        if choice not in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']:
            print("Invalid choice. Please enter 1-12 or q.")
            continue
        
        try:
            num1 = float(input("Enter first number: "))
            
            if choice in ['7', '8', '9', '10', '11']:
                # These operations only need one number
                num2 = None
                
                if choice == '7':
                    result = sine(num1)
                    print(f"Result: sin({num1}°) = {result}")
                elif choice == '8':
                    result = cosine(num1)
                    print(f"Result: cos({num1}°) = {result}")
                elif choice == '9':
                    result = tangent(num1)
                    print(f"Result: tan({num1}°) = {result}")
                elif choice == '10':
                    try:
                        result = log10(num1)
                        print(f"Result: log10({num1}) = {result}")
                    except ValueError as e:
                        print(f"Error: {e}")
                        continue
                elif choice == '11':
                    try:
                        result = ln(num1)
                        print(f"Result: ln({num1}) = {result}")
                    except ValueError as e:
                        print(f"Error: {e}")
                        continue
            
            else:
                num2 = float(input("Enter second number: "))
                
                if choice == '1':
                    result = add(num1, num2)
                    print(f"Result: {num1} + {num2} = {result}")
                elif choice == '2':
                    result = subtract(num1, num2)
                    print(f"Result: {num1} - {num2} = {result}")
                elif choice == '3':
                    result = multiply(num1, num2)
                    print(f"Result: {num1} * {num2} = {result}")
                elif choice == '4':
                    try:
                        result = divide(num1, num2)
                        print(f"Result: {num1} / {num2} = {result}")
                    except ValueError as e:
                        print(f"Error: {e}")
                        continue
                elif choice == '5':
                    try:
                        result = power(num1, num2)
                        print(f"Result: {num1} ^ {num2} = {result}")
                    except ValueError as e:
                        print(f"Error: {e}")
                        continue
                elif choice == '6':
                    try:
                        result = square_root(num1)
                        print(f"Result: √{num1} = {result}")
                    except ValueError as e:
                        print(f"Error: {e}")
                        continue
                elif choice == '12':
                    try:
                        result = factorial(num1)
                        print(f"Result: {num1}! = {result}")
                    except ValueError as e:
                        print(f"Error: {e}")
                        continue
            
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")

if __name__ == '__main__':
    calculator()
