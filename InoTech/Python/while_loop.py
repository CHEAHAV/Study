# while loop
print("Counting down from 5 : ")
counter = 5
while counter > 0 : 
    print(counter)
    counter -= 1
print("Blast off!")

#user input validation
print("\n number guessing game : ")
secret_number = 7
guess = None
attempts = 0

while guess != secret_number : 
    guess = int(input("Guess a number between 1 - 10 : "))
    attempts += 1
    
    if(guess < secret_number) : 
        print("Too low!")
    elif(guess > secret_number) : 
        print("Too hight")
    else : 
        print(f"Correct! you guess it in {attempts} attempt.")
        
#infinite loop with break condition
print("\nEnter number (0 to quit) : ")
total = 0
count = 0
while True : 
    num = int(input("Enter a number : "))
    if(num == 0) : 
        break
    total += num
    count += 1
    if(count > 0) : 
        print(f"Averate: {total / count:.2f}")
    else : 
        print("No number entered.")