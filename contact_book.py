# Searcy Kwon Python Essentials SBA 1

contacts = {}
# Function to add a new contact
def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    # Check that the name is not empty.
    if name == "":
        print("Contact name cannot be empty.")
        return
    # Check whether the contact already exists.
    # casefold() makes the comparison ignore capitalization.
    for existing_name in contacts:
        if existing_name.casefold() == name.casefold():
            print(f"{existing_name} already exists. Contact not added.")
            return
    # Ask for the phone number.
    phone = input("Enter phone number: ").strip()
    # Remove common formatting characters to validate the digits.
    digits = phone.replace(" ", "").replace("-", "")
    digits = digits.replace("(", "").replace(")", "")
    # Allow an optional plus sign at the beginning.
    if digits.startswith("+"):
        digits = digits[1:]
    # Validate the phone number.
    if not digits.isdigit() or not (7 <= len(digits) <= 15):
        print("Invalid phone number. Please enter 7-15 digits.")
        return
    # Add the contact to the dictionary.
    contacts[name] = phone
    print(f"Contact '{name}' added successfully!")
# Function to display all contacts
def view_contacts(contacts):
    # Check whether the dictionary is empty.
    if not contacts:
        print("Your contact list is empty.")
        return
    print("\nYour Contacts:")
    # Sort contacts alphabetically by name.
    for name in sorted(contacts, key=str.casefold):
        print(f"{name}: {contacts[name]}")
# Function to search for a contact
def search_contact(contacts):
    search_name = input("Enter a name or part of a name: ").strip()
    if search_name == "":
        print("Please enter a name to search.")
        return
    found = False
    # Search through the dictionary for matching names.
    for name, phone in contacts.items():
        # Allow partial matches and ignore capitalization.
        if search_name.casefold() in name.casefold():
            print(f"Found: {name} - {phone}")
            found = True
    # Display a message if no matching contact was found.
    if not found:
        print(f"No contacts found matching '{search_name}'.")
# Function to delete a contact
def delete_contact(contacts):
    name = input("Enter the name of the contact to delete: ").strip()
    # Search for the contact, ignoring capitalization.
    for existing_name in contacts:
        if existing_name.casefold() == name.casefold():
            # Delete the contact from the dictionary.
            del contacts[existing_name]
            print(f"Contact '{existing_name}' deleted successfully!")
            return
    # If the loop finishes without finding the contact:
    print(f"Contact '{name}' was not found.")
# Function to display the menu
def display_menu():
    print("\nContact Book Menu:")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
# Main function that runs the application
def main():
    # Keep displaying the menu until the user chooses to exit.
    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue
        # Determine which function to execute.
        if choice == 1:
            add_contact(contacts)
        elif choice == 2:
            view_contacts(contacts)
        elif choice == 3:
            search_contact(contacts)
        elif choice == 4:
            delete_contact(contacts)
        elif choice == 5:
            print("Thank you for using the Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 5.")
# Start the application.
if __name__ == "__main__":
    main()