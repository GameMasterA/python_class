print("=" * 50)
print("STUDENT RESULT MANAGEMENT SYSTEM")
print("=" * 50)

while True:
    print("\nMenu")
    print("1. Enter Student Results")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        num_students = int(input("\nHow many students do you want to enter? "))

        for student in range(1, num_students + 1):

            print(f"\nStudent {student}")

            name = input("Enter student name: ")

            total_score = 0
            subjects = 3

            for subject in range(1, subjects + 1):
                score = float(input(f"Enter score for Subject {subject}: "))
                total_score += score

            average = total_score / subjects

            print("\n----- RESULT -----")
            print("Name:", name)
            print("Average:", round(average, 2))

            # Nested If Statements
            if average >= 50:

                if average >= 70:
                    grade = "A"
                elif average >= 60:
                    grade = "B"
                else:
                    grade = "C"

                status = "PASS"

            else:

                if average >= 45:
                    grade = "D"
                else:
                    grade = "F"

                status = "FAIL"

            print("Grade:", grade)
            print("Status:", status)
            print("-" * 25)

    elif choice == "2":
        print("Thank you for using the system.")  
        break

    else:
        print("Invalid option. Try again.")