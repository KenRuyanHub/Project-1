import os

def Dequeue():
    global dq_rear, dq_front, dq_arr, dq_max_size
    
    dq_max_size = 5
    dq_arr = [None] * dq_max_size
    dq_rear = -1
    dq_front = -1

    def insert_rear():
        global dq_rear, dq_front

        if (dq_rear + 1) % dq_max_size == dq_front:
            print("\nDeque overflow!\n")
        else:
            try:
                add_item = int(input("\nInput the element for the deque at the rear: "))
            except ValueError:
                print("Invalid input! Enter an integer.")
                input("Press Enter...")
                return

            if dq_front == -1:
                dq_front = 0

            dq_rear = (dq_rear + 1) % dq_max_size
            dq_arr[dq_rear] = add_item
            print(f"\nElement {add_item} added at the rear.\n")

        input("Press Enter key to return to the menu...")

    def insert_front():
        global dq_rear, dq_front

        if (dq_rear + 1) % dq_max_size == dq_front:
            print("\nDeque overflow!\n")
        else:
            try:
                add_item = int(input("\nInput the element for the deque at the front: "))
            except ValueError:
                print("Invalid input! Enter an integer.")
                input("Press Enter...")
                return

            if dq_front == -1:
                dq_front = dq_rear = 0
            else:
                dq_front = (dq_front - 1 + dq_max_size) % dq_max_size

            dq_arr[dq_front] = add_item
            print(f"\nElement {add_item} added at the front.\n")

        input("Press Enter key to return to the menu...")

    def delete_front():
        global dq_rear, dq_front

        if dq_front == -1:
            print("\nDeque underflow!\n")
        else:
            print(f"\nElement deleted from the front is: {dq_arr[dq_front]}")

            if dq_front == dq_rear:
                dq_front = dq_rear = -1
            else:
                dq_front = (dq_front + 1) % dq_max_size

        input("Press Enter key to return to the menu...")

    def delete_rear():
        global dq_rear, dq_front

        if dq_front == -1:
            print("\nDeque underflow!\n")
        else:
            print(f"\nElement deleted from the rear is: {dq_arr[dq_rear]}")

            if dq_front == dq_rear:
                dq_front = dq_rear = -1
            else:
                dq_rear = (dq_rear - 1 + dq_max_size) % dq_max_size

        input("Press Enter key to return to the menu...")

    def traverse():
        if dq_front == -1:
            print("\nDeque is empty!\n")
        else:
            print("\nDeque elements are:", end=" ")
            i = dq_front
            while True:
                print(dq_arr[i], end=" ")
                if i == dq_rear:
                    break
                i = (i + 1) % dq_max_size
            print()

        input("\nPress Enter key to return to the menu...")

    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    def main():
        while True:
            clear_screen()
            print("\n=== DEQUE USING ARRAY ===\n")
            print("1. Insert at Rear")
            print("2. Insert at Front")
            print("3. Delete from Rear")
            print("4. Delete from Front")
            print("5. Traverse")
            print("6. Exit")

            choice = input("Enter Your Choice (1-6): ")

            if choice == '1':
                insert_rear()
            elif choice == '2':
                insert_front()
            elif choice == '3':
                delete_rear()
            elif choice == '4':
                delete_front()
            elif choice == '5':
                traverse()
            elif choice == '6':
                print("\nThank you for using Deque! :)\n")
                return
            else:
                print("Invalid Choice. Please try again.")
                input("\nPress Enter key to return to the menu...")
    if __name__ == "_main__":
        main()



Dequeue()
