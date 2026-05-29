def calculate_grade(average):
    # Determines the letter grade based on the average score.
    if average >= 85:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "F"

def get_scores():
    # Helper to collect and validate subject scores.
    try:
        math = float(input("Enter Math score: "))
        science = float(input("Enter Science score: "))
        english = float(input("Enter English score: "))
        avg = (math + science + english) / 3
        return {"Math": math, "Science": science, "English": english, "Average": round(avg, 2), "Grade": calculate_grade(avg)}
    except ValueError:
        print("Invalid input! Please enter numerical values for scores.")
        return None

def add_student(records):
    name = input("Enter student name: ").strip()
    if name in records:
        print(f"Error: Student '{name}' already exists.")
    else:
        data = get_scores()
        if data:
            records[name] = data
            print(f"Student {name} added successfully!")

def update_student(records):
    name = input("Enter the name of the student to update: ").strip()
    if name in records:
        print(f"Updating records for {name}:")
        data = get_scores()
        if data:
            records[name] = data
            print("Record updated successfully!")
    else:
        print(f"Error: Student '{name}' not found.")

def delete_student(records):
    name = input("Enter the name of the student to delete: ").strip()
    if name in records:
        del records[name]
        print(f"Student '{name}' has been removed.")
    else:
        print(f"Error: Student '{name}' not found.")

def display_students(records):
    if not records:
        print("\nNo records found.")
        return

    print("\n" + "="*70)
    print(f"{'Name':<15} {'Math':<10} {'Science':<10} {'English':<10} {'Avg':<10} {'Grade':<5}")
    print("-" * 70)
    for name, info in records.items():
        print(f"{name:<15} {info['Math']:<10} {info['Science']:<10} {info['English']:<10} {info['Average']:<10} {info['Grade']:<5}")
    print("="*70 + "\n")

def main():
    student_records = {}
    
    while True:
        print("--- Student Grades Manager ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ")

        if choice == '1':
            add_student(student_records)
        elif choice == '2':
            update_student(student_records)
        elif choice == '3':
            delete_student(student_records)
        elif choice == '4':
            display_students(student_records)
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()