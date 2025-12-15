def module1():
    while True:
        clear_screen()
        print("\n--- Module 1 ---\nTITLE : Introduction to Data Structure and Python\n")
        print("1. Basic Syntax Example:")
        print("2. Variables and Data Types:")
        print("3. Example of a Python Function:")
        print("4. RETURN TO MAIN")

        choice = input("Enter choice (1-4): ")
        if choice == '1':
            sample1()
        elif choice == '2':    
            sample2()
        elif choice == '3':    
            sample3()
        elif choice == '4':    
            print("RETURING BACK TO MAIN MENU...\nThank you for using me :)")
            break
        else:    
            print("Ivalid Choice! Try again...")
            input("Press Enter key to return to Main Menu...")

def sample1(): 
    clear_screen()   
    print("Hello, World!")
    input("Press Enter key to return to Main Menu...")


def sample2():
    clear_screen() 
    x = 10 # Integer
    y = 3.14 # Float
    name = "Alice" # String
    is_active = True # Boolean
    print(x)
    print(y)
    print(name)
    print(is_active)
    input("Press Enter key to return to Main Menu...")

def sample3():    
    clear_screen() 
    def greet(name):
        print(f"Hello, {name}!")
    greet("Alice")
    input("Press Enter key to return to Main Menu...")

def clear_screen():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


module1()