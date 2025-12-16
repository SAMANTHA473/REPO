print("=== ENROLLMENT SYSTEM ===")

name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = int(input("Enter Age: "))

courses = ["BSIT", "BSCS", "BSEMC"]
print("\nAvailable Courses:")
for i, course in enumerate(courses, 1):
    print(f"{i}. {course}")

course_choice = int(input("Select Course (1-3): "))
selected_course = courses[course_choice - 1]

subjects = int(input("Enter number of subjects: "))
rate = 1500
total_payment = subjects * rate

print("\n--- ENROLLMENT SUMMARY ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", selected_course)
print("Subjects:", subjects)
print("Total Payment: ₱", total_payment)
