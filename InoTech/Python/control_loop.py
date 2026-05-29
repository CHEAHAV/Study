# break out of a loop
print("Finding the first number divisible by 7 : ")
for num in range(1, 50) : 
    if(num % 7) == 0 : 
        print(f"Found : {num}")
        break
    
# Breaking in nested loops
print("\n Searching for a specific coordinate : ")
for x in range(1,4) :
    for y in range(1, 4) :
        print(f"Checking({x}, {y})")
        if(x * y) == 6 :
            print(f"Found coordinate : ({x}, {y})")
            break
        
# Skipping even numbers
print("odd numbers from 1 to 10 : ")
for num in range (1, 11) : 
    if num % 2 == 0 : 
        continue
    print(num)
    
#Skipping invalid data
print("\nProcessing scores (skipping negative) :")
scores = [85, -10, 64, 87, -23, 66, 105]
valid_score = []
for score in scores :
    if score < 0 or score > 100 :
        continue
    valid_score.append(score)

print(f"Valid score : {valid_score}")
print(f"Average valid score : {sum(valid_score)/ len(valid_score):.2f}")