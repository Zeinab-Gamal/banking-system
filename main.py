import json

DATA_FILE = "data.json"


# ================= Helper Functions =================

def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


def convert_currency(amount, currency):
    rates = {"USD": 30, "SAR": 9, "EGP": 1}
    return amount * rates.get(currency, 0)


# ================= Auth Functions =================

def register(users):
    user = {}
    user["Name"] = input("Enter Your Name: ")
    user["Mail"] = input("Enter Your Mail: ")
    user["Gender"] = input("Enter Your Gender: ")
    user["City"] = input("Enter Your City: ")
    user["Phone"] = input("Enter Your Phone Number: ")
    user["Age"] = input("Enter Your Age: ")
    user["Id"] = len(users)
    user["Password"] = input("Enter Your Password: ")
    user["Balance"] = int(input("Enter The Balance: "))

    users.append(user)
    save_data(users)
    print(f"You Have Signed Up Successfully! Your ID is {user['Id']}")


def login(users):
    Id = int(input("Enter Your Id: "))
    Password = input("Enter Your Password: ")
    for user in users:
        if Id == user["Id"] and Password == user["Password"]:
            print(f"Welcome Back, {user['Name']}!")
            return Id
    print("Invalid ID or Password")
    return None


# ================= Banking Functions =================

def deposit(users, user_id):
    amount = int(input("Enter Amount to Deposit: "))
    currency = input("Enter Currency (USD/SAR/EGP): ")
    converted = convert_currency(amount, currency)
    if converted == 0:
        print("Invalid Currency")
        return
    users[user_id]["Balance"] += converted
    save_data(users)
    print("Deposit successful. Balance:", users[user_id]["Balance"], "EGP")


def withdraw(users, user_id):
    amount = int(input("Enter Amount to Withdraw: "))
    currency = input("Enter Currency (USD/SAR/EGP): ")
    converted = convert_currency(amount, currency)
    if converted == 0:
        print("Invalid Currency")
        return
    if converted <= users[user_id]["Balance"]:
        users[user_id]["Balance"] -= converted
        save_data(users)
        print("Withdrawal successful. Balance:", users[user_id]["Balance"], "EGP")
    else:
        print("Insufficient Balance")


def transfer(users, user_id):
    amount = int(input("Enter Amount to Transfer: "))
    currency = input("Enter Currency (USD/SAR/EGP): ")
    acc = int(input("Enter Receiver Account ID: "))
    converted = convert_currency(amount, currency)

    if converted == 0:
        print("Invalid Currency")
        return

    if 0 <= acc < len(users) and acc != user_id:
        if converted <= users[user_id]["Balance"]:
            users[user_id]["Balance"] -= converted
            users[acc]["Balance"] += converted
            save_data(users)
            print(f"{converted} EGP transferred successfully to {users[acc]['Name']}")
        else:
            print("Insufficient Balance")
    else:
        print("Invalid Account ID")


def show_account(users, user_id):
    print("Your Account Info:", users[user_id])


# ================= Main Program =================

def main():
    users = load_data()

    while True:
        print("\n=== Banking System ===")
        print("1. LOGIN")
        print("2. REGISTER")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            user_id = login(users)
            if user_id is not None:
                while True:
                    print("\n--- Account Menu ---")
                    print("0. Deposit")
                    print("1. Transfer")
                    print("2. Show Account")
                    print("3. Withdraw")
                    print("4. Logout")
                    sub_choice = input("Enter choice: ")

                    if sub_choice == "0":
                        deposit(users, user_id)
                    elif sub_choice == "1":
                        transfer(users, user_id)
                    elif sub_choice == "2":
                        show_account(users, user_id)
                    elif sub_choice == "3":
                        withdraw(users, user_id)
                    elif sub_choice == "4":
                        print("Logged out.")
                        break
                    else:
                        print("Invalid Choice")

        elif choice == "2":
            register(users)

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main()
