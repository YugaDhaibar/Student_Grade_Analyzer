
print("\n========================================")
print("          STUDENT GRADE ANALYZER")
print("========================================")

student_name = input("Enter Student Name: ").strip()

subjects = {}

for i in range(5):
    while True:
        subject = input(f"\nEnter Subject {i + 1} Name: ").strip()

        if subject and subject not in subjects:
            break
        print("Invalid or duplicate subject name. Try again.")

    while True:
        try:
            marks = float(input(f"Enter {subject} Marks (0-100): "))

            if 0 <= marks <= 100:
                break
            print("Invalid marks! Enter between 0 and 100.")

        except ValueError:
            print("Invalid input! Enter numbers only.")

    subjects[subject] = marks

total_marks = sum(subjects.values())
average_marks = total_marks / len(subjects)

if average_marks >= 90:
    grade = "A+"
elif average_marks >= 80:
    grade = "A"
elif average_marks >= 70:
    grade = "B"
elif average_marks >= 60:
    grade = "C"
elif average_marks >= 35:
    grade = "D"
else:
    grade = "F"

if all(mark >= 35 for mark in subjects.values()):
    result = "PASS"
else:
    result = "FAIL"

print("\n========================================")
print("             FINAL REPORT")
print("========================================")
print(f"Student Name : {student_name}")
print("----------------------------------------")
print("SUBJECT             MARKS")

for subject, marks in subjects.items():
    print(f"{subject:<20} {marks:>6.2f}")

print("----------------------------------------")
print(f"Total Marks  : {total_marks:.2f} / 500")
print(f"Average      : {average_marks:.2f}%")
print(f"Grade        : {grade}")
print(f"Result       : {result}")
print("========================================")
print("       END OF STUDENT REPORT")
print("========================================")
