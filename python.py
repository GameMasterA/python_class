
def main():
    print("Please enter your details below:")
    first_name = input("First Name: ").strip()
    last_name  = input("Last Name: ").strip()
    state      = input("State: ").strip()
    lga        = input("LGA (Local Government Area): ").strip()
    course     = input("Course: ").strip()

    # 1. Format the data line
    user_data = f"Name: {first_name} {last_name} | State: {state} | LGA: {lga} | Course: {course}\n"
    
    # 2. Append the new data to the file
    with open("names.txt", "a") as file:
        file.write(user_data)
    print("\n--- Data successfully saved to names.txt ---")

    # 3. Read and display the updated file content
    print("\nCurrent content of names.txt:")
    try:
        with open("names.txt", "r") as file:
            print(file.read(), end="")
    except FileNotFoundError:
        print("The file names.txt does not exist yet.")

main()