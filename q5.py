def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # 1. Validation: Ensure both inputs are numbers (int or float)
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        print("Both num and divisor must be numeric.")
        return False
    
    # 2. Safety Check: distinct handling for division by zero
    if divisor == 0:
        return False
        
    # 3. Logic: If remainder is 0, it is divisible
    result = num % divisor == 0
    print(result)
    return result



# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

print("Test Case 1: check_divisibility(10, 2)")
check_divisibility(10, 2)

print("\nTest Case 2: check_divisibility(7, 3)")
check_divisibility(7, 3)