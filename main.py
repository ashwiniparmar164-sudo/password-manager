from vault import add_password, view_passwords

while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")

        add_password(website, username, password)

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        print("Thank You For Using Password Manager!")
        break

    else:
        print("Invalid Choice!")
