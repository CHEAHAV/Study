# simple
print("Hello world")
name = "Snoopy"
age = 20
print(name)
print(age)
print("My name is : ", name, "and I'm : ", age, "years old")

#input and output
name = input("Enter name : ")
print("Hello ", name)
age = int(input("Enter age : "))
print("I'm ", age, "years old")
price = float(input("Enter price of coca : "))
print("Price of coca is : ", price)

a = int(input("Enter number of A : "))
b = int (input("Enter number of B : "))
sum = a + b
print("A + B = ", sum)

# input and output with f
name = input("Enter your name : ")
age = int(input("Enter your age"))
print(f"Hello my name's {name} and i'm {age} years old")

#split number
a, b = input("Enter two number : ").split()
a = int(a)
b = int(b)
print("Sum : ", a + b)
