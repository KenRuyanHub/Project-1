import os
from typing import List, Tuple

def clear_screen() -> None:
    """Clear the terminal screen (cross-platform)."""
    command = "cls" if os.name == "nt" else "clear"
    os.system(command)


def display_array(values: List[float]) -> None:
    """Display the array in a readable format."""
    if not values:
        print("[empty array]")
        return
    print("Array:", ", ".join(str(v) for v in values))


def bubble_sort(values: List[float], /, reverse: bool = False, show_passes: bool = False) -> Tuple[List[float], int]:
    """Perform an in-place bubble sort on a copy of `values`.

    Args:
        values: list of numbers to sort
        reverse: sort descending when True (ascending when False)
        show_passes: print the array after each outer pass

    Returns:
        A tuple of (sorted_list, swap_count)
    """
    arr = values.copy()
    n = len(arr)
    swap_count = 0

    for i in range(n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            left = arr[j]
            right = arr[j + 1]
            should_swap = (left > right) if not reverse else (left < right)
            if should_swap:
                arr[j], arr[j + 1] = right, left
                swap_count += 1
                swapped = True
        if show_passes:
            print(f"After pass {i+1}: ", end="")
            display_array(arr)
        if not swapped:
            break

    return arr, swap_count


def read_numbers_from_input(prompt: str = "Enter numbers separated by commas: ") -> List[float]:
    """Read a comma-separated list of numbers from the user and return as floats.

    Empty input returns an empty list.
    """
    raw = input(prompt).strip()
    if not raw:
        return []
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    numbers: List[float] = []
    for part in parts:
        try:
            num = float(part)
            numbers.append(num)
        except ValueError:
            print(f"Warning: '{part}' is not a number and will be ignored.")
    return numbers


def main_menu() -> None:
    """Interactive menu for bubble sort operations."""
    current: List[float] = []
    clear_screen()
    menu_text = (
        "\nBubble Sort - Main Menu\n"
        "1) Enter / Replace array\n"
        "2) Display current array\n"
        "3) Bubble sort (ascending)\n"
        "4) Bubble sort (descending)\n"
        "5) Bubble sort with passes shown (ascending)\n"
        "6) Clear screen\n"
        "7) Exit\n"
    )

    while True:
        print(menu_text)
        choice = input("Choose an option [1-7]: ").strip()

        if choice == "1":
            new_values = read_numbers_from_input()
            current = new_values
            print("Array updated.")

        elif choice == "2":
            display_array(current)

        elif choice == "3":
            if not current:
                print("Array is empty. Enter values first.")
                continue
            sorted_arr, swaps = bubble_sort(current, reverse=False, show_passes=False)
            print("Sorted (ascending):")
            display_array(sorted_arr)
            print(f"Swaps performed: {swaps}")

        elif choice == "4":
            if not current:
                print("Array is empty. Enter values first.")
                continue
            sorted_arr, swaps = bubble_sort(current, reverse=True, show_passes=False)
            print("Sorted (descending):")
            display_array(sorted_arr)
            print(f"Swaps performed: {swaps}")

        elif choice == "5":
            if not current:
                print("Array is empty. Enter values first.")
                continue
            print("Showing passes (ascending):")
            sorted_arr, swaps = bubble_sort(current, reverse=False, show_passes=True)
            print("Result:")
            display_array(sorted_arr)
            print(f"Swaps performed: {swaps}")

        elif choice == "6":
            clear_screen()

        elif choice == "7":
            print("Exiting. Goodbye!")
            break

        else:
            print("Invalid choice. Please choose a number 1-7.")


if __name__ == "__main__":
    try:
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting (keyboard interrupt). Goodbye!")
import os

def bubble_sort(arr):
	n = len(arr)
	for i in range(n - 1):
		swapped = False
		for j in range(n - 1 - i):
			if arr[j] > arr[j + 1]:
				arr[j], arr[j + 1] = arr[j + 1], arr[j]
				swapped = True
		if not swapped:
			break
	return arr


def parse_input_to_ints(s):
	tokens = s.replace(',', ' ').split()
	if not tokens:
		return []
	nums = []
	for t in tokens:
		nums.append(int(t))
	return nums

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
	
def main():
	clear_screen()
	
	print("BUBBLE SORT - simple demonstration\n")
	try:
		raw = input("Enter integers separated by spaces or commas: ")
	except (EOFError, KeyboardInterrupt):
		print('\nNo input provided. Exiting.')
		return

	try:
		arr = parse_input_to_ints(raw)
	except ValueError:
		print("Invalid input: please enter only integers separated by spaces or commas.")
		return

	if not arr:
		print("No numbers to sort. Exiting.")
		return

	print("\nUnsorted:", arr)
	sorted_arr = bubble_sort(arr.copy())
	print("Sorted:  ", sorted_arr)


if __name__ == '__main__':
	main()
