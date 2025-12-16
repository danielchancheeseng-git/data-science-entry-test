def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    # 1. Check if the key exists to satisfy the print requirement
    if key in dct:
        print(dct[key])
    
    # 2. Update the dictionary (works for both new and existing keys)
    dct[key] = value
    
    # 3. Return the modified dictionary
    print(dct)
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

print("Test Case 1: update_dictionary({}, 'name', 'Alice')")
update_dictionary({}, "name", "Alice")

print("\nTest Case 2: update_dictionary({'age': 25}, 'age', 26)")
update_dictionary({"age": 25}, "age", 26)