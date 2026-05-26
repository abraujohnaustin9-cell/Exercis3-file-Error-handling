try:
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    with open("users.txt", "a") as f:
        f.write(f"{username} - {age}\n")

    print("\nSaved Users:")
    with open("users.txt", "r") as f:
        for line in f:
            print(line.strip())

except ValueError:
    print("Invalid input! Age must be a number.")

finally:
    print("System complete.")