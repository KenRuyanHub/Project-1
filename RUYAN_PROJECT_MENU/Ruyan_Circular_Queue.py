import os
def CircularQueue():
    global cq_rear, cq_front, cq_arr, cq_max_size
    
    cq_max_size = 5
    cq_rear = -1
    cq_front = -1
    cq_arr = [None] * cq_max_size

    def enqueue():
        global cq_rear, cq_front

        if (cq_rear + 1) % cq_max_size == cq_front:
            print("\nQueue Overflow!")
        else:
            try:
                add_item = int(input("\nInput the element for the queue: "))
            except ValueError:
                print("Invalid input! Please enter an integer")
                input("Press Enter to return...")
                return

            if cq_front == -1:
                cq_front = 0

            cq_rear = (cq_rear + 1) % cq_max_size
            cq_arr[cq_rear] = add_item

            print(f"\nElement '{add_item}' has been enqueued.")
            print(f"Front Index: {cq_front}, Rear Index: {cq_rear}")
            print(f"Queue Array: {cq_arr}")

        input("\nPress Enter key to return to the menu....")

    def dequeue():
        global cq_rear, cq_front

        if cq_front == -1:
            print("\nQueue Underflow! The queue is empty.")
        else:
            dequeued_item = cq_arr[cq_front]
            print(f"\nThe item to be dequeued is: {dequeued_item}")
            confirm = input("Are you sure you want to delete this item? (Y/N): ")

            if confirm.lower() == 'y':
                print(f"The deleted element is: {dequeued_item}")
                cq_arr[cq_front] = None

                if cq_front == cq_rear:
                    cq_front = -1
                    cq_rear = -1
                else:
                    cq_front = (cq_front + 1) % cq_max_size

                print(f"Front Index: {cq_front}, Rear Index: {cq_rear}")
                print(f"Queue Array: {cq_arr}")
            else:
                print("Deletion has been cancelled.")

        input("\nPress Enter key to return to the menu....")

    def traverse():
        if cq_front == -1:
            print("\nThe queue is empty!")
        else:
            print("\nThe element(s) in the queue are (Front -> Rear):")

            i = cq_front
            while True:
                print(f"| {cq_arr[i]} ", end="")
                if i == cq_rear:
                    break
                i = (i + 1) % cq_max_size

            print("|\n")

            print(f"Current State: front = {cq_front}, rear = {cq_rear}")
            print(f"Queue Array: {cq_arr}")

        input("\nPress ENTER key to return to the MENU...")

    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    def main():
        while True:
            clear_screen()
            print("\n====== CIRCULAR QUEUE USING ARRAY ======")
            print("1. Enqueue")
            print("2. Dequeue")
            print("3. Traverse")
            print("4. Exit")

            choice = input("\nEnter your choice (1-4): ")

            if choice == '1':
                enqueue()
            elif choice == '2':
                dequeue()
            elif choice == '3':
                traverse()
            elif choice == '4':
                print("\nExiting Circular Queue...")
                break
            else:
                print("Invalid choice. Please try again.")
                input("Press Enter to continue...")
    if __name__ == "__main__":
        main()

CircularQueue()