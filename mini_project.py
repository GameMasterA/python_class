student_id=(1001, 1002)
student_name=str(input("Enter your name: "))
courses=str(input("Enter your course: "))

student={
    "student_id": student_id,
    "student_name": student_name,
    "course": courses
    
}

students=[]
students.append(student)
course=set()
course.add(courses)
print("students record: ")
print(students)

print(student_id[1])