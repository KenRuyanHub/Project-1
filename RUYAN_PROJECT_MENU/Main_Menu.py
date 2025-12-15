def clear_screen():   
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
clear_screen()
print("=====Main Menu=====")
print("1. Module 1 (Introduction to Data Structure and Python)")
print("2. Module 2 (Arrays)")
print("3. Module 3 (Stack)")
print("4. Module 4 (Queue / Circular Queue / Deque)")
print("5. Module 5 (Sorting)")
print("6. Module 6 (Searching)")
print("7. Exit")
choice = input("Choose a module to run (1-7): ").strip()

if choice == '1':
    import Ruyan_Module1
    Ruyan_Module1.module1()
elif choice == '2':
    import Ruyan_Module2
    Ruyan_Module2.module2()
elif choice == '3':
    import Ruyan_Module3
    Ruyan_Module3.module3()
elif choice == '4':
    import Ruyan_Module4
    Ruyan_Module4.module4()
elif choice == '5':
    import Ruyan_Module5_Bubble_Sort
    Ruyan_Module5_Bubble_Sort.main_menu()
elif choice == '6':
    import Ruyan_Module6_Binary_Search
    Ruyan_Module6_Binary_Search.main_menu()
elif choice == '7':
    print("Exiting the program. Thank you!")
    exit()
else:
    print("Invalid choice! Please try again.")  
    input("Press Enter to continue...")
