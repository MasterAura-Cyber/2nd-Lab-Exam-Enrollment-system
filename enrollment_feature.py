students = []

def add_student(students):
    student_id = input("Enter Student ID: ").strip().upper()
    if not student_id:
        print("Student ID is required!")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()
    year_level = input("Enter Year Level: ").strip()

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "year_level": year_level,
        "subjects": [],
    })
    print("Student added successfully!")

def view_students(students):
    if not students:
        print("No students registered.")
        return

    for student in students:
        print("----------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Year Level:", student["year_level"])

while True:
    choice = input("1-Add student  2-View students  0-Exit: ").strip()

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "0":
        break
    else:
        print("Invalid choice")