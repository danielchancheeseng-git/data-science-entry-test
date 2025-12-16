def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    # 1. Validation: Ensure the input is a string
    if not isinstance(s, str):
        raise TypeError("Input must be a string.")
    
    # 2. Logic: Return the string sliced with a step of -1
    result = s[::-1]
    print(result)
    return result


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

print("Test Case 1: string_reverse('Hello World')")
string_reverse("Hello World")

print("\nTest Case 2: string_reverse('Python')")
string_reverse("Python")
