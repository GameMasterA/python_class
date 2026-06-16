try:
    num1 = int(input("Enter the first number: "))
    print("The result of 10 divided by your number is:", 10 / num1)
except ValueError:
    print("Num1 is not an integer or it is zero, which cannot be used for division.")
except ZeroDivisionError:
    print("Cannot divide by zero. Please enter a non-zero integer.")