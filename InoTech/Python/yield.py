# basic generator
def simple_generator():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5
    
gen = simple_generator()
print(next(gen))

for value in gen:
    print(value)
    
    
def infinite_counter():
    count = 0
    while True :
        yield count
        count +=1
        
counter = infinite_counter()
print(next(counter))
print(next(counter))
print(next(counter))
print(next(counter))