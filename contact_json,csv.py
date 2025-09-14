import json
import os
import csv

contact_file = "contact.json"
export_file = "exportcontact.csv"

# Load existing contacts safely
data = []
if os.path.exists(contact_file):
    try:
        with open(contact_file, "r") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print("Warning: contact.json is empty or corrupted. Starting with an empty contact list.")
        data = []

# Step 2: Append new contact
def new_contact():
    while True:
        name = input('Enter the name: ').strip()
        if name:
            break
        else:
            print('Name cannot be empty.')
    while True:
        phone = input('Enter phone number: ')
        if phone.isdigit() and len(phone) == 10:
            break
        else:
            print('Invalid phone number')

    new = {'Name': name, 'phone': phone}
    data.append(new)

    # Write updated list back
    with open(contact_file, "w") as file:
        json.dump(data, file, indent=4)

def view():
    try:
        with open(contact_file, 'r') as file:
            contacts = json.load(file)
            if not contacts:
                print("No contacts to display.")
            else:
                for x in contacts:
                    print(f"Name: {x['Name']}, Phone: {x['phone']}")
    except (json.JSONDecodeError, FileNotFoundError):
        print("No contacts found or file is corrupted.")

# To search contact
def search_contact():
    search = input('Type contact name: ').lower()
    found = False
    try:
        with open(contact_file, 'r') as file:
            contacts = json.load(file)
            for x in contacts:
                if x.get("Name", '').lower() == search:
                    print(x)
                    found = True

            if not found:
                print(f"There is no contact saved with name '{search}'.\nThank you.")
    except (FileNotFoundError, json.JSONDecodeError):
        print('File not found or file is corrupted')

# For deleting
def delete_number():
    del_contact = input('Name for deleting contact: ').lower()
    try:
        with open(contact_file, 'r') as file:
            contact = json.load(file)
            updated_contacts = [c for c in contact if del_contact != c['Name'].lower()]
            if len(updated_contacts) != len(contact):
                with open(contact_file, "w") as file:
                    json.dump(updated_contacts, file, indent=4)
                print(f"Contact '{del_contact}' deleted successfully.")
            else:
                print("Contact not found.")
    except (FileNotFoundError, json.JSONDecodeError):
        print('File not found or file is corrupted')

# Export to CSV
def export_to_csv():
    try:
        with open(contact_file, 'r') as file:
            contact = json.load(file)
        if not contact:
            print('No contact to export')
            return

        with open(export_file, 'w', newline='') as file:
            fieldnames = ['Name', 'phone']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(contact)
            print('Contacts exported successfully')
    except (FileNotFoundError, json.JSONDecodeError):
        print('File not found or file is corrupted')

def main():
    while True:
        print('--------Phone number view and save--------')
        print('1. View')
        print('2. Save new contact')
        print('3. Search any contact')
        print('4. Delete number')
        print('5. Export to CSV')
        print('6. Exit')
        user_input = input('Enter your choice: ')
        if user_input == '2':
            new_contact()
        elif user_input == '1':
            view()
        elif user_input == '6':
            print("Thank you for using.")
            break
        elif user_input == '3':
            search_contact()
        elif user_input == '4':
            delete_number()
        elif user_input == '5':
            export_to_csv()
        else:
            print('Invalid input')

main()
