
name=input("Enter your name: ")
score=int(input("Enter your score: "))
if score >= 80:
    print(name, "Your grade is A")
elif score >= 70:
    print(name, "Your grade is B")
elif score >= 60:
    print(name, "Your grade is C")
elif score >= 50:
    print(name, "Your grade is D")
else:
    print(name, "Your grade is F")
    
    