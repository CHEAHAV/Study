# Copy file content
with open('withopen.txt', 'r') as withopen:
    with open('destination.txt', 'w') as dest:
        dest.write(withopen.read())

# Process a CSV file
with open('data.csv', 'r') as file:
    for line in file:
        # Split by comma and strip whitespace
        fields = [field.strip() for field in line.split(',')]
        print(fields)