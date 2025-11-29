#Implement a dictionary-based phonebook with add, search, and delete options.
# this question is part on the five words, first-Add Contact, Second-Search Contact, and Third-Delete Contact, Forth-Display Contact, and Exit.

#Prem kumar
#sunny kumar
#team name-R Group

class Phonebook:
    def __init__(self):
        self.phonebook = {}

    def add(self, name, number):
        self.phonebook[name] = number
        print(f"Contact {name} added successfully!") 

    def search(self, name):
        if name in self.phonebook:
            print(f"Name: {name}, Number: {self.phonebook[name]}")
        else:
            print(f"Contact {name} not found!")

    def delete(self, name):
        if name in self.phonebook:
            del self.phonebook[name]
            print(f"Contact {name} deleted successfully!")
        else:
            print(f"Contact {name} not found!")

    def display(self):
        if not self.phonebook:
            print("Phonebook is empty!")
        else:
            for name, number in self.phonebook.items():
                print(f"Name: {name}, Number: {number}")

def main():
    phonebook = Phonebook()
    while True:
        print("\nPhonebook Options:")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Display Contacts")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter name: ")
            number = input("Enter number: ")
            phonebook.add(name, number) 
        elif choice == "2":
            name = input("Enter name to search: ")
            phonebook.search(name)
        elif choice == "3":
            name = input("Enter name to delete: ")
            phonebook.delete(name)
        elif choice == "4":
            phonebook.display()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()