#Nested if

age=int(input("Enter your age: "))
is_verify=True

if age>17:
    print("You're an adult.")
    if is_verify==True:
        print("You are verified.")
else:
    print("You are not verified.")
    print("You can go home.") 