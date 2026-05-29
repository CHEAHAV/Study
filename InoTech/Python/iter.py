# Basic usage with a list with iter and next
my_list = [1, 2, 3, 4, 5]
iterator = iter(my_list)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))

# simulating a for loop
def simulate_for_loop(iterable):
    iterator = iter(iterable)
    try:
        while True:
            item = next(iterator)
            print(f"Processing : {item}")
    except StopIteration:
        print("Finished processing all item")
    
simulate_for_loop(['apple', 'banana', 'chhery', 'mango'])