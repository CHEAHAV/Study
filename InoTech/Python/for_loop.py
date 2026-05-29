# for loop
print("Counting from 1 to 5 : ")
for i in range(1,6):
    print(i)
    
#looping for a list    
fruits = ["apple", "cherry", "banana", "Mango"]
print("\nFavorite fruit is : ")
for fruit in fruits : 
    print(f"{fruit}")
    
# looping with index using enumerate
print("\nFruits with index : ")
for index, fruit in enumerate(fruit) : 
    print(f"{index + 1}. {fruit}")
    
# looping for dictionary
student = {"name" : "Snoopy", "age" : 21, "major" : "Computer Science"}
print("\nStudent information : ")
for key, value in student.items() : 
    print(f"{key} : {value}")