def module4():
    while True:
        clear_screen()
        print("=====Module_4 (Queue)=====")
        print("1. Basic Queue Operations")
        print("2. Circular Queue Operations")
        print("3. Deque Operations")
        print("4. Exit to Main Menu")
        choice = input("Choose a sample to run (1-4): ").strip()
        if choice == '1':
            sample_queue_operations()
        elif choice == '2':
            sample_circular_queue_operations()
        elif choice == '3':
            sample_deque_operations()
        elif choice == '4':
            return
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")
            
def clear_screen():    
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

        
def sample_queue_operations():
    clear_screen()
    max_size = 3
    rear = -1
    front = -1
    queue_arr = [None] * max_size
    def enqueue():
        global rear, front
        if rear == max_size - 1:
            print("\nQueue overflow!")
        else:
            add_item = int(input("\nInput the element for the queue: "))
            if front == -1:
                front = 0
            rear += 1
            queue_arr[rear] = add_item
            print(f"\nElement '{add_item}' has been queued")
        input("\nPress Enter key to return to the menu...")

    def dequeue():
        global rear, front
        if front == -1 or front > rear:
            print("\nQueue underflow!")
        else:
            print(f"\nThe item to be dequeued is '{queue_arr[front]}'.")
            confirm = input("Are you sure you want to delete this item? (Y/N): ")
            if confirm.lower() == 'y':
                print(f"The deleted element is: '{queue_arr[front]}'.")
                front += 1
                if front > rear:
                    front = rear = -1
            else:
                print("Deletion has been cancelled.")
        input("\nPress Enter key to return to the menu...")

    def traverse():
        if front == -1 or front > rear:
            print("\nQueue is empty!")
        else:
            print("\nQueue elements are:", end=" ")
            for i in range(front, rear + 1):
                print(queue_arr[i], end=" ")
            print()
        input("\nPress Enter key to return to the menu...")

    def queue_menu():
        while True:
            clear_screen()
            print("\n--- Module 4 ---\nTITLE : Queues and Dequeues")
            print("QUEUE using Array\n")
            print("1. ENQUEUE")
            print("2. DEQUEUE")
            print("3. TRAVERSE")
            print("4. RETURN TO MAIN")
            choice = input("Enter Your Choice (1-4): ")
            if choice == '1':
                enqueue()
            elif choice == '2':
                dequeue()
            elif choice == '3':
                traverse()
            elif choice == '4':
                print("RETURNING BACK TO MAIN MENU...\nThank you for using me! :)\n")
                break
            else:
                print("\nInvalid Choice. Please try again.")
                input("\nPress Enter key to return to the menu...")
    queue_menu()

def sample_circular_queue_operations():
    clear_screen()
    def main():
        global front, rear, queue_arr, max_size
        max_size = index_size()
        front = -1
        rear = -1
        queue_arr = [None] * max_size

        while True:
            clear_screen()
            print("--- CIRCULAR QUEUE MENU ---")
            print("1. Enqueue")
            print("2. Dequeue")
            print("3. Traverse")
            print("4. Exit")
            choice = input("Enter your choice (1-4): ")
            
            if choice == '1':
                enqueue()
            elif choice == '2':
                dequeue()
            elif choice == '3':
                travers()
            elif choice == '4':
                print("Exiting the program.")
                break
            else:
                print("Invalid choice! Please enter a number between 1 and 4.")
                input("Press Enter to return to menu...")

    def index_size():
        while True:
            clear_screen()
            try:
                size = int(input("Enter the MAX_SIZE for your queue: "))
                if size < 1:
                    print("Queue size must be at least 1. Try again.")
                    input("\nPress Enter to continue...")
                    continue
                return size
            except ValueError:
                print("Invalid input. Please enter an integer value.")

    def enqueue():
        clear_screen()
        global rear, front, queue_arr, max_size
        if (rear + 1) % max_size == front:
            print("\nQueue is full!")
            input("\nPress Enter to continue...")
            return
        else:
            print(f"Current Queue: front = {front}, rear = {rear}, queue_arr = {queue_arr}")
            item = input("\nEnter the item to enqueue: ")
            if front == -1:
                front = 0
            rear = (rear + 1) % max_size
            queue_arr[rear] = item
            print(f"Enqueued: {item}")

        print(f"\nNew Queue: front = {front}, rear = {rear}, queue_arr = {queue_arr}")
        input("\nPress Enter to continue...")

    def dequeue():
        clear_screen()
        global front, rear, queue_arr, max_size
        if front == -1:
            print("\nQueue is empty!")
            input("\nPress Enter to continue...")
            return
        else:
            item = queue_arr[front]
            print(f"Current Queue: front = {front}, rear = {rear}, queue_arr = {queue_arr}")
            print(f"\nDeleted item is: {item}")
            confirm = input("Do you want to delete this item? (Y/N): ")
            
            if confirm.lower() == 'n':
                print("Deletion cancelled.")
                return
            else:
                queue_arr[front] = None
                if front == rear:
                    front = -1
                    rear = -1
                else:
                    front = (front + 1) % max_size
                print(f"\nDequeued: {item}")

        print(f"New Queue: front = {front}, rear = {rear}, queue_arr = {queue_arr}")
        input("\nPress Enter to continue...")

    def travers():
        clear_screen()
        global front, rear, queue_arr, max_size
        if front == -1:
            print("\nQueue is empty!")
        else:
            print(f"Current Queue: front = {front}, rear = {rear}, queue_arr = {queue_arr}")
            print("\nCurrent Queue elements:")
            i = front
            while True:
                print(queue_arr[i], end=" ")
                if i == rear:
                    break
                i = (i + 1) % max_size
            print()
        input("\nPress Enter to continue...")

    main()
    
    input("Press Enter key to return to Main Menu...")
    
def sample_deque_operations():
            clear_screen()
            max_size = 5
            deque_arr = [None] * max_size
            rear = -1
            front = -1

            def insert_rear():
                global rear, front
                if (rear + 1) % max_size == front:
                    print("\nDeque overflow!\n")
                else:
                    add_item = int(input("\nInput the element for the deque at the rear: "))
                    if front == -1:
                        front = 0
                    rear = (rear + 1) % max_size
                    deque_arr[rear] = add_item
                    print(f"\nElement {add_item} added at the rear.\n")
                input("Press Enter key to return to the menu...")


            # Function to insert an element at the front
            def insert_front():
                global rear, front
                if (rear + 1) % max_size == front:
                    print("\nDeque overflow!\n")
                else:
                    add_item = int(input("\nInput the element for the deque at the front: "))
                    if front == -1:  # Inserting the first element
                        front = 0
                        rear = 0
                    elif front == 0:
                        front = max_size - 1
                    else:
                        front = (front - 1 + max_size) % max_size
                    deque_arr[front] = add_item
                    print(f"\nElement {add_item} added at the front.\n")
                input("Press Enter key to return to the menu...")


            # Function to delete an element from the rear
            def delete_rear():
                global rear, front
                if front == -1:
                    print("\nDeque underflow!\n")
                else:
                    print("\nElement deleted from the rear is:", deque_arr[rear])
                    if front == rear:  # Deque has only one element, reset it
                        front = rear = -1
                    else:
                        rear = (rear - 1 + max_size) % max_size  # Move rear backward in a circular way
                input("\nPress Enter key to return to the menu...")


            # Function to delete an element from the front
            def delete_front():
                global rear, front
                if front == -1:
                    print("\nDeque underflow!\n")
                else:
                    print("\nElement deleted from the front is:", deque_arr[front])
                    if front == rear:  # Deque has only one element, reset it
                        front = rear = -1
                    else:
                        front = (front + 1) % max_size
                input("\nPress Enter key to return to the menu...")



            # Function to print all elements in the deque
            def traverse():
                if front == -1:
                    print("\nDeque is empty!\n")
                else:
                    print("\nDeque elements are:", end=" ")
                    i = front
                    while i != rear:
                        print(deque_arr[i], end=" ")
                        i = (i + 1) % max_size
                    print(deque_arr[i])  # Print the last element (rear)
                input("\nPress Enter key to return to the menu...")



            # Main function
            def main():
                while True:
                    clear_screen()
                    # Display the menu for deque operations
                    print("\n--- MAIN MENU ---")
                    print("DEQUE using Array\n")
                    print("1. Insert at Rear")
                    print("2. Insert at Front")
                    print("3. Delete from Rear")
                    print("4. Delete from Front")
                    print("5. Traverse")
                    print("6. Exit")

                    choice = int(input("\nEnter your choice: "))

                    if choice == 1:
                        insert_rear()
                    elif choice == 2:
                        insert_front()
                    elif choice == 3:
                        delete_rear()
                    elif choice == 4:
                        delete_front()
                    elif choice == 5:
                        traverse()
                    elif choice == 6:
                        print("\nExiting...")
                        break
                    else:
                        print("\nInvalid choice! Try again.")
                        input("Press Enter to continue...")
            main()