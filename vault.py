import json

FILE_NAME = "passwords.json"


def load_passwords():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []


def save_passwords(passwords):
    with open(FILE_NAME, "w") as file:
        json.dump(passwords, file, indent=4)


def add_password(website, username, password):
    passwords = load_passwords()

    passwords.append({"website": website, "username": username, "password": password})

    save_passwords(passwords)

    print("Password Saved Successfully!")


def view_passwords():
    passwords = load_passwords()

    if len(passwords) == 0:
        print("No Passwords Found!")
        return

    print("\n===== SAVED PASSWORDS =====")

    for entry in passwords:
        print(f"\nWebsite : {entry['website']}")
        print(f"Username: {entry['username']}")
        print(f"Password: {entry['password']}")
        print("-" * 30)
