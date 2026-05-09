"""
Develop a contact management system using list and dictionary where users can add, update, search, and
delete contacts.
"""
def contact_management_system():   

    contacts = {}

    while True:
        print("\nContact Management System")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice (1/2/3/4/5): ")

        if choice == '1':
            name = input("Enter contact name: ")
            phone = input("Enter contact phone number: ")
            contacts[name] = phone
            print(f"Contact '{name}' added successfully.")
        elif choice == '2':
            name = input("Enter contact name to update: ")
            if name in contacts:
                phone = input("Enter new phone number: ")
                contacts[name] = phone
                print(f"Contact '{name}' updated successfully.")
            else:
                print(f"Contact '{name}' not found.")
        elif choice == '3':
            name = input("Enter contact name to search: ")
            if name in contacts:
                print(f"Contact '{name}': {contacts[name]}")
            else:
                print(f"Contact '{name}' not found.")
        elif choice == '4':
            name = input("Enter contact name to delete: ")
            if name in contacts:
                del contacts[name]
                print(f"Contact '{name}' deleted successfully.")
            else:
                print(f"Contact '{name}' not found.")
        elif choice == '5':
            print("Exiting the Contact Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")
# Call the contact management system function
contact_management_system()     
"""Output:
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 1
Enter contact name: John Doe
Enter contact phone number: 1234567890
Contact 'John Doe' added successfully.
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 3
Enter contact name to search: John Doe
Contact 'John Doe': 1234567890
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 2
Enter contact name to update: John Doe
Enter new phone number: 0987654321
Contact 'John Doe' updated successfully.
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 3
Enter contact name to search: John Doe
Contact 'John Doe': 0987654321
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact   
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 4
Enter contact name to delete: John Doe
Contact 'John Doe' deleted successfully.
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 3
Enter contact name to search: John Doe
Contact 'John Doe' not found.
Contact Management System
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1/2/3/4/5): 5
Exiting the Contact Management System. Goodbye!
"""