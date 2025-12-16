def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    # 1. Initialize an index counter
    i = 0
    
    # 2. Loop while the index is less than the length of the list
    while i < len(lst):
        # Check if the current element is negative
        if lst[i] < 0:
            print(lst[i])  # Return immediately if found
            return lst[i]
        # Increment the index to check the next number
        i += 1
            
    # 3. If the loop finishes without finding anything, return the string
    print("No negatives")
    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenarios:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

print("Test Case 1: find_first_negative([3, 5, -1, 7, -2, 8])")
find_first_negative([3, 5, -1, 7, -2, 8])

print("\nTest Case 2: find_first_negative([2, 10, 7, 0])")
find_first_negative([2, 10, 7, 0])