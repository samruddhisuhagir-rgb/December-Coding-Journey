def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a*b

def divide(a, b):
    if b != 0:
        return a/b
    else:
        return "Error! Division by 0 not possible"

a = float(input("Enter first number: "))
b = float(input("Enetr second number: "))

print("Choose operation: \n1. Addition \n2. Subtraction \n3. Multiplication \n4. Division")

n = int(input("Enter choice: "))

if n == 1:
    print("Result: ", add(a, b))
elif n == 2:
    print("Result: ", subtract(a, b))
elif n == 3:
    print("Result: ", multiply(a, b))
elif n == 4:
    print("Result: ", divide(a, b))
else:
    print("Error! Enter an appropriate choice")
