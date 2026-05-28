contacts = []
def display_menu():
    print("\n--- CONTACT BOOK MENU ---")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
while True:
    display_menu()
    choice = input("Choose an option (1-6): ")
    if choice == '1':
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")
        contacts.append({"name": name, "phone": phone, "email": email, "address": address})
        print("Contact added successfully!")
    elif choice == '2':
        print("\n--- CONTACT LIST ---")
        if not contacts:
            print("No contacts found.")
        for i, contact in enumerate(contacts, 1):
            print(f"{i}. Name: {contact['name']}, Phone: {contact['phone']}")
    elif choice == '3':
        query = input("Search by Name or Phone: ").lower()
        found = False
        for contact in contacts:
            if query in contact['name'].lower() or query in contact['phone']:
                print(f"\nFound: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}, Address: {contact['address']}")
                found = True
        if not found:
            print("No matching contact found.")
    elif choice == '4':
        name_to_update = input("Enter the Name of the contact to update: ").lower()
        for contact in contacts:
            if contact['name'].lower() == name_to_update:
                contact['phone'] = input(f"Enter new phone (current: {contact['phone']}): ")
                contact['email'] = input(f"Enter new email (current: {contact['email']}): ")
                contact['address'] = input(f"Enter new address (current: {contact['address']}): ")
                print("Contact updated successfully!")
                break
        else:
            print("Contact not found.")
    elif choice == '5':
        name_to_delete = input("Enter the Name of the contact to delete: ").lower()
        for i, contact in enumerate(contacts):
            if contact['name'].lower() == name_to_delete:
                del contacts[i]
                print("Contact deleted successfully!")
                break
        else:
            print("Contact not found.")
    elif choice == '6':
        print("Exiting Contact Book. Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")