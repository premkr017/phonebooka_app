class Phonebook:
    def __init__(self):
        self.personal phonebook = {}

    def add(self, name, number):
        self.personal phonebook[name] = number
        print(f"Contact {name} added successfully!")

    def search(self, name):
        if name in self.personal phonebook:
            print(f"Name: {name}, Number: {self.personal phonebook[name]}")
        else:
            print(f"Contact {name} not found!")

    def delete(self, name):
        if name in self.personal phonebook:
            del self.personal phonebook[name]
            print(f"Contact {name} deleted successfully!")
        else:
            print(f"Contact {name} not found!")

    def display(self):
        if not self.personal phonebook:
            print("personal Phonebook is empty!")
        else:
            for name, number in self.personal phonebook.items():
                print(f"Name: {name}, Number: {number}")

def main():
    personal phonebook = personal Phonebook()
    while True:
        print("\npersonalPhonebook Options:")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Display Contacts")

        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter name: ")
            number = input("Enter number: ")
            personal phonebook.add(name, number)
        elif choice == "2":
            name = input("Enter name to search: ")
            personal phonebook.search(name)
        elif choice == "3":
            name = input("Enter name to delete: ")
            personal phonebook.delete(name)
        elif choice == "4":
            personalphonebook.display()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()