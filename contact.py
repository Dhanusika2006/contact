import json
import os

FILE_NAME = "contacts.json"

# Load contacts
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# Save contacts
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")

    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone})

    save_contacts(contacts)
    print(" Contact added!")

# View contacts
def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print(" No contacts found.")
        return

    print("\nContact List:")
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. {contact['name']} - {contact['phone']}")

# Search contact
def search_contact():
    name = input("Enter name to search: ")
    contacts = load_contacts()

    found = False
    for contact in contacts:
        if name.lower() in contact["name"].lower():
            print(f" Found: {contact['name']} - {contact['phone']}")
            found = True

    if not found:
        print(" Contact not found.")

# Delete contact
def delete_contact():
    contacts = load_contacts()

    view_contacts()
    try:
        choice = int(input("Enter contact number to delete: "))
        deleted = contacts.pop(choice - 1)
        save_contacts(contacts)
        print(f" Deleted: {deleted['name']}")
    except:
        print(" Invalid choice.")

# Menu
def main():
    while True:
        print("\n--- Contact Book ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print(" Goodbye!")
            break
        else:
            print(" Invalid choice")

if __name__ == "__main__":
    main()