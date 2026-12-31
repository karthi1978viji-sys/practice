
contacts = {}


def add_contact():
    name = input("Enter name: ")

    try:
        age = int(input("Enter age: "))
    except ValueError:
        print("Please enter a valid age.")
        return

    contacts[name] = age
    print("Contact added successfully!")


def search_contact():
    name = input("Enter name to search: ")

    if name in contacts:
        print("Name:", name)
        print("Age:", contacts[name])
    else:
        print("Contact not found.")


def delete_contact():
    name = input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


def list_all():
    if contacts:
        for name, age in contacts.items():
            print("Name:", name, "| Age:", age)
    else:
        print("No contacts available.")


def count_contacts():
    return len(contacts)


def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. List All Contacts")
        print("5. Count Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            delete_contact()

        elif choice == "4":
            list_all()

        elif choice == "5":
            print("Total contacts:", count_contacts())

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
