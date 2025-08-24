CONTACTS_FILE = "contacts.txt"

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    try:
        with open(CONTACTS_FILE, "a") as f:
            f.write(f"{name},{phone}\n")
        print("Contact added.")
    except Exception as e:
        print("Error:", e)

def view_contacts():
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.readlines()
        if contacts:
            for c in contacts:
                name, phone = c.strip().split(",")
                print(f"{name} - {phone}")
        else:
            print("No contacts found.")
    except FileNotFoundError:
        print("No contacts file found yet.")

def search_contact():
    search = input("Enter name to search: ").lower()
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.readlines()
        found = False
        for c in contacts:
            name, phone = c.strip().split(",")
            if search in name.lower():
                print(f"{name} - {phone}")
                found = True
        if not found:
            print("No contact found.")
    except FileNotFoundError:
        print("No contacts file found yet.")

def main():
    while True:
        print("\n1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
