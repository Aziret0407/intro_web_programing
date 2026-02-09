# Lab 5. Introduction to Python
# Student: (впиши своё имя)

# ---------- Task 1: Hello World ----------
print("Hello, world!")

# ---------- Task 2: Variables ----------
name = "Ivan"
print("Name:", name)

a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# ---------- Task 3: Swap variables ----------
a, b = b, a
print("After swap:")
print("a =", a)
print("b =", b)

# ---------- Task 4: Constant and circle area ----------
PI = 3.14159
radius = 5
area = PI * radius ** 2
print("Circle area:", area)

# ---------- Task 5: Input / Output ----------
user_name = input("Enter your name: ")
user_age = input("Enter your age: ")
print("My name is", user_name, "and I am", user_age, "years old.")

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
z = float(input("Enter third number: "))

sum_numbers = x + y + z
average = sum_numbers / 3
product = x * y * z

print("Sum:", sum_numbers)
print("Average:", average)
print("Product:", product)
