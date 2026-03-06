import json


def load_data():
    try:
        with open("database.json", "r") as file:
            return json.load(file)
    except:
        return {}


def save_data(data):
    with open("database.json", "w") as file:
        json.dump(data, file, indent=4)



def sign_up():
    data = load_data()

    username = input("Enter username: ")

    if username in data:
        print("User already exists!")
        return

    password = input("Enter password: ")
    balance = float(input("Enter initial balance: "))

    data[username] = {
        "password": password,
        "balance": balance
    }

    save_data(data)
    print("Account created successfully!")



def log_in():
    data = load_data()

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in data and data[username]["password"] == password:
        print("Login successful!")
        dashboard(username)
    else:
        print("Invalid username or password")



def dashboard(username):
    while True:
        data = load_data()

        print("\n--- Dashboard ---")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Logout")

        choice = input("Choose option: ")

        if choice == "1":
            print("Your balance:", data[username]["balance"])

        elif choice == "2":
            deposit(username)

        elif choice == "3":
            withdraw(username)

        elif choice == "4":
            transfer(username)

        elif choice == "5":
            break

        else:
            print("Invalid choice")



def deposit(username):
    data = load_data()

    amount = float(input("Enter amount: "))
    data[username]["balance"] += amount

    save_data(data)
    print("Deposit successful")



def withdraw(username):
    data = load_data()

    amount = float(input("Enter amount: "))

    if amount > data[username]["balance"]:
        print("Insufficient balance")
    else:
        data[username]["balance"] -= amount
        save_data(data)
        print("Withdraw successful")



def transfer(username):
    data = load_data()

    receiver = input("Enter receiver username: ")

    if receiver not in data:
        print("User not found")
        return

    amount = float(input("Enter amount: "))

    if amount > data[username]["balance"]:
        print("Insufficient balance")
        return

    data[username]["balance"] -= amount
    data[receiver]["balance"] += amount

    save_data(data)
    print("Transfer successful")



def main():
    while True:
        print("\n--- Digital Wallet ---")
        print("1. Sign Up")
        print("2. Log In")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            sign_up()

        elif choice == "2":
            log_in()

        elif choice == "3":
            break

        else:
            print("Invalid choice")


main()