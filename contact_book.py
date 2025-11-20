'''roblem:
Make a small contact book using a dictionary — where names are keys and phone numbers are values.

📞 Contact Book Menu
1. Add Contact
2. View All
3. Search Contact
4. Delete Contact
5. Exit
Enter choice: 1
Enter name: Alice
Enter phone number: 9876543210
✅ Contact added.

📞 Contact Book Menu
1. Add Contact
2. View All
3. Search Contact
4. Delete Contact
5. Exit
Enter choice: 1
Enter name: Bob
Enter phone number: 9123456789
✅ Contact added.

📞 Contact Book Menu
1. Add Contact
2. View All
3. Search Contact
4. Delete Contact
5. Exit
Enter choice: 2

All Contacts:
Alice : 9876543210
Bob : 9123456789

📞 Contact Book Menu
1. Add Contact
2. View All
3. Search Contact
4. Delete Contact
5. Exit
Enter choice: 3
Enter name to search: Bob
Bob : 9123456789

📞 Contact Book Menu
1. Add Contact
2. View All
3. Search Contact
4. Delete Contact
5. Exit
Enter choice: 4
Enter name to delete: Alice
🗑️ Deleted Alice
📞 Contact Book Menu
1. Add Contact
2. View All'''
contacts = {}
while True:
    print("📞Contact book menu\n1. Add Contact\n2. View All\n3. Search Contact\n4. Delete Contact\n5. Exit")
    l = int(input("Enter choice(choose by number): "))
    
    if l == 1:
        w = input("Enter a name to add: ")
        x = int(input("Enter a phone number: "))
        contacts[w] = x
        print("📞Contact added!")
        
    elif l == 2:
        if len(contacts) == 0:
            print("You have no one added.")
        else:
            print("All contacts:")
            for key, value in contacts.items():
                print(f"{key} : {value}")
    
    elif l == 3:
        
        u = input("Who do you want to search: ").strip()
        
        
        value = x
        for key, value in contacts.items():
            if key == u and value == x:
                print(f"{key} : {value}")
    elif l == 4:
        s = input("Who would you like to delete?")
        if s not in contacts:
            print("This user does not exist")
        elif s in contacts:
            del contacts[s]
            print(f"🗑️Deleted {s}")
    elif l == 5:
        break
    else:
        print("Please choose out of the options!")
    