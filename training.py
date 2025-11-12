def welcome():
    print("📚 Welcome to the Library Management System 📚")
    print("---------------------------------------------")
def continue_or_exit():
    choice = input("Do you want to continue? (yes/no): ").lower()
    if choice == "no":
        print("Thank you for visiting the library!")
        exit()
    return True
def show_library():
    print("\nAvailable Books in Library:")
    print("1. Atomic Habits - James Clear")
    print("2. The Alchemist - Paulo Coelho")
    print("3. Python Crash Course - Eric Matthes")
    print("4. Rich Dad Poor Dad - Robert Kiyosaki")
    print("5. The Power of Habit - Charles Duhigg")
import webbrowser
def book_selection():
    choice = int(input("\nEnter the book number you want to read: "))
    if choice == 1:
        print("You selected: Atomic Habits - A guide to building good habits.")
        webbrowser.open("https://jamesclear.com/atomic-habits")
    elif choice == 2:
        print("You selected: The Alchemist - A story about dreams and destiny.")
    elif choice == 3:
        print("You selected: Python Crash Course - Learn Python programming fast!")
    elif choice == 4:
        print("You selected: Rich Dad Poor Dad - Learn about financial education.")
    elif choice == 5:
        print("You selected: The Power of Habit - Understand how habits work.")
    else:
        print("Invalid choice, please try again.")
def main():
    welcome()
    while True:
        continue_or_exit()
        show_library()
        book_selection()
        again = input("\nDo you want to choose another book? (yes/no): ").lower()
        if again == "no":
            print("Goodbye! 👋")
            break
main()
