class Person :
    def __init__(self, name, age, city = "Unknown"):
        self.name = name
        self.age = age
        self.city = city
        self.create_at = "now"
    
    def __str__(self):
        return f"Person(name : {self.name}, age : {self.age})"
    
    def __repr__(self):
        return f"Person('{self.name}, {self.age}')"
    
person1 = Person("Snoopy", 22)
person2 = Person("Dara", 19, "Phnom Penh")
print(person1)
print(person2)