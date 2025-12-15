import os
A = [1, 3, 5, 7, 9, 11, 13]
x = 7

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def binary_search(A, x):
    clear_screen()
    # A = sorted array
    # x = value to be searched


    lowerBound = 0
    upperBound = len(A) - 1

    while True:
        # If bounds cross, x is not in the list
        if upperBound < lowerBound:
            return "x does not exist."

        # Compute midpoint
        midPoint = lowerBound + (upperBound - lowerBound) // 2

        # Compare midpoint value with x
        if A[midPoint] < x:
            lowerBound = midPoint + 1
        elif A[midPoint] > x:
            upperBound = midPoint - 1
        else:
            # Found x
            return f"x found at location {midPoint}"

print(binary_search(A, x))