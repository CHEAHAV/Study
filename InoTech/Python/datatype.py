# whole number, positive or negative
x = 10
y = -5
z = 0
print(f"X : {x}, Y : {y}, Z{z}")

# Operations
print(10 + 3)   # 13 (Addition)
print(10 - 3)   # 7  (Subtraction)
print(10 * 3)   # 30 (Multiplication)
print(10 / 3)   # 3.333... (True division, returns float)
print(10 // 3)  # 3  (Floor division, returns int)
print(10 % 3)   # 1  (Modulo/Remainder)
print(10 ** 3)  # 1000 (Exponentiation)

# Decimal numbers
pi = 3.14149
temp = -2.5
scientific = 2.5e3  # 2500.0 (2.5 × 10³)

print(f"pi : {pi}, temp : {temp}, scientific : {scientific}")

# Complex numbers (real + imaginary)
z = 3 + 4j
print(z.real)  # 3.0
print(z.imag)  # 4.0
print(z.conjugate())  # (3-4j)

# string
s1 = 'hello'
s2 = "Hello"
s3 = """"Hi"""

print(f"s1 : {s1}, s2 : {s2}, s3 : {s3}")

text = "python"
print(text + "is fun!")
print(text * 3)
print("py" in text)

text = "Python Programing "
# Indexing (start with 0)
print(text[0]) #p
print(text[-1]) #g

# Slicing [start:end:step]
print(text[0:6])    # 'Python' (0 to 5)
print(text[7:])     # 'Programming' (7 to end)
print(text[:6])     # 'Python' (start to 5)
print(text[::2])    # 'Pto rgamn' (every 2nd character)
print(text[::-1])   # 'gnimmargorP nohtyP' (reverse)

text = "  Python Programming  "
print(text.lower())          # '  python programming  '
print(text.upper())          # '  PYTHON PROGRAMMING  '
print(text.strip())          # 'Python Programming' (remove spaces)
print(text.replace("P", "J")) # '  Jython Jrogramming  '
print(text.split())          # ['Python', 'Programming']
print("Py" in text)          # True
print(text.find("Pro"))      # 9 (position)
print(text.count("P"))       # 2

# String formating
name = "Alice"
age = 25

# f-strings (Python 3.6)
print(f"My name is {name} and I'm {age} years old")

# .format() method
print("My name is {} and I'm {} years old".format(name, age))

# % formatting (old style)
print("My name is %s and I'm %d years old" % (name, age))