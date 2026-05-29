with open('example.txt', 'r+') as file:  # Read and write mode
    # Get current position
    position = file.tell()
    print(f"Current position: {position}")
    
    # Read first 5 characters
    print(file.read(5))
    
    # Move to beginning
    file.seek(0)
    
    # Read from beginning
    print(file.read())