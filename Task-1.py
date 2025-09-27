# Task 1: Create a Dictionary of Student Marks

def student_marks():
    marks = {
        "Alice": 85,
        "Bob": 78,
        "Charlie": 92,
        "David": 74,
        "Eva": 89
    }
    name = input("Enter the student's name: ")
    if name in marks:
        print(f"{name}'s marks: {marks[name]}")
    else:
        print("Student not found.")
if __name__ == "__main__":
    student_marks()
