#program to check blood presssure
systolic=int(input("Enter your systolic blood pressure: "))
diastolic=int(input("Enter your diastolic blood pressure: "))
if systolic > 60 and diastolic > 80:
    print("Your blood pressure is low.")
elif systolic > 70 and diastolic > 100:
    print("Your blood pressure is Very low.")
elif systolic > 100 and diastolic > 120:
    print("Your blood pressure is normal.")
else:
    print("You are not healthy, please see a doctor immediately.")