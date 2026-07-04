contacts = {}

# Add Contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    contacts[name] = phone
    print("Contact Added Successfully!")

# View Contacts
def view_contacts():
    if len(contacts) == 0:
        print("No Contacts Available.")
    else:
        print("\nContact List:")
        for name, phone in contacts.items():
            print(name, ":", phone)

# Search Contact
def search_contact():
    name = input("Enter Name to Search: ")
    if name in contacts:
        print("Phone Number:", contacts[name])
    else:
        print("Contact Not Found!")

# Delete Contact
def delete_contact():
    name = input("Enter Name to Delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact Deleted Successfully!")
    else:
        print("Contact Not Found!")

# Update Contact
def update_contact():
    name = input("Enter Name to Update: ")
    if name in contacts:
        new_phone = input("Enter New Phone Number: ")
        contacts[name] = new_phone
        print("Contact Updated Successfully!")
    else:
        print("Contact Not Found!")

# Main Menu
def menu():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter Choice (1-6): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Thank You!")
            break
        else:
            print("Invalid Choice! Try Again.")

menu()
