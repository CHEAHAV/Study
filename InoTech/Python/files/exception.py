try:
    with open('file.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error : File not found")
except PermissionError:
    print("Error : No Permission to read file!")
except Exception as e:
    print(f"Unexpected error : {e}")