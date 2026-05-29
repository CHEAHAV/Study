# write to a file
file = open('file.txt', 'w')
file.write("Hello world!\n"),
file.write("This is a second line.\n")
file.close()

# Reading from a file
file = open('file.txt','r')
content = file.read()
print(content)
file.close()

# Reading file by line
file = open('file.txt','r')
lines = file.readlines()
for line in lines:
    print(line.strip())
    file.close()