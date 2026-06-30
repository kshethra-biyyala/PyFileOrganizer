"""
1.Shows a menu
2.Takes user input
3.Calls the matching function from file_manager.py.
4.Wrapped in try/except so the program never crashes on bad input or a runtime error.
"""

from file_manager import (
    rename_files,
    sort_files,
    delete_empty_files,
    count_files,
    search_files,
    list_present_files
)

from logger import write_log, write_error


def display_menu():
    print("\n")
    print("     PYTHON FILE AUTOMATION SYSTEM")
    print("\n")
    print("1. Rename Files")
    print("2. Sort Files by Type (Move or Copy)")
    print("3. Delete Empty Files")
    print("4. Count Files")
    print("5. Search Files by Name")
    print("6. List Present Files")
    print("7. Exit")
    print("\n")


def main():
    # Log that a new session has started
    write_log("Program Started")

    while True:  # Keep showing the menu until the user chooses to exit

        display_menu()

        try:
            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                print("\nRenaming Files...\n")
                rename_files()

            elif choice == "2":
                print("\nSorting Files...\n")
                action_choice = input("Do you want to (M)ove or (C)opy files? [M/C]: ").strip().lower()
                if action_choice == 'c':
                    sort_files(action="copy")
                else:
                    sort_files(action="move")

            elif choice == "3":
                print("\nDeleting Empty Files...\n")
                delete_empty_files()

            elif choice == "4":
                print("\nCounting Files...\n")
                count_files()

            elif choice == "5":
                print("\nSearching Files...\n")
                query = input("Enter file name or keyword to search: ").strip()
                search_files(query)

            elif choice == "6":
                print("\nListing Present Files...\n")
                list_present_files()

            elif choice == "7":
                print("\nThank you for using the program.")
                write_log("Program Closed")
                break  # Exit the while loop, ending the program

            else:
                print("\nInvalid choice! Please enter a number between 1 and 7.")

        # Lets the user press Ctrl+C to stop the program cleanly
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            write_error("KeyboardInterrupt")
            break

        # Catches anything unexpected so the menu loop never crashes
        except Exception as e:
            print("\nUnexpected Error:", e)
            write_error(str(e))


# Only runs main() when this file is executed directly
# (not when it's imported elsewhere)
if __name__ == "__main__":
    main()
