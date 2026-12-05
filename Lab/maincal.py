import calculator_project.calculator as calculator

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", calculator.add(a, b))
print("Subtraction:", calculator.sub(a, b))
print("Multiplication:", calculator.mul(a, b))
print("Division:", calculator.div(a, b))
print("Power:", calculator.power(a, b))
print("Square root of first number:", calculator.square_root(a))
