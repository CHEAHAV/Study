# if
age = 18
if age >= 18 : 
    print("You are adult!")

# if else
number = 7
if number % 2 == 0 : 
    print(f"{number} is even")
else :
    print(f"{number} is odd")
    
# if elif    
score = int(input("Enter Score : "))
if(score >= 90) : 
    grade = "A"
elif(score >= 80) : 
    grade = "B"
elif(score >= 70) :
    grade = "C"
elif(score >= 60) :
    grade = "D"
elif(score >= 50) :
    grade = "E"
else : grade = "F"
print(f"Score is : {score} and grade is {grade}")

#Nested conditionals
temperature = int(input("Enter temperature : "))
weather = input("Enter the weather (sunny or not sunny) : ")

if temperature > 30 : 
    if weather == "sunny" : 
        print("The weather is hot")
    else : 
        print("The weather not hot")
elif temperature > 20 : 
    print("The weather is simple")
else : 
    print("The weather is cool!")
    
# ternary operator
age = int(input("Enter age : "))
status = "Adult" if age >= 18 else "Minor"
print(f"Status : {status}")

x = 10
y = 20
max_value = x if x > y else y
print(f"Max value is : {max_value}")