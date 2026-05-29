# write to file
with open ('withopen.txt', 'w') as file:
    file.write("Hello world!\n")
    file.write("This is line two\n")
    file.write("This is line three\n")
# if write with open file will be close auto

# writing multiple line
lines = ['Line 1\n', 'Line 2\n', 'Line 3\n']
with open('withopen.txt', 'w') as file:
    file.writelines(lines)
    
# Reading entire file
with open('withopen.txt', 'r') as file:
    content = file.read()
    print(content)

# Reading line by line
with open('withopen.txt', 'r') as file:
    for line in file:
        print(line.strip())  # strip() removes newline characters

# Reading all lines into a list
with open('withopen.txt', 'r') as file:
    lines = file.readlines()
    print(lines)

# Reading specific number of characters
with open('withopen.txt', 'r') as file:
    first_10_chars = file.read(10)
    print(first_10_chars)
    
 # Appending to a file
with open('withopen.txt', 'a') as file:
    file.write('This line was appended.\n')
    file.write('Another appended line.\n')
