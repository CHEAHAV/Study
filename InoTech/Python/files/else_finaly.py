def process_file(filename):
    file = None
    try:
        file.open(filename, 'r')
        content = file.read()
        processed = content.upper()
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    except IOError as e:
        print(f"I/O error occurrend: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error : {e}")
        return None
    else:
        print("File processed successfully")
        return processed
    finally:
        if file and not file.closed:
            file.close()
            print("File close in finally block")

result = process_file('file.txt')
print(result)