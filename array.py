# Creating a list (acts like an array)
numbers = [10, 20, 30, 40, 50]

# Accessing elements
print("First element:", numbers[0])  
print("Last element:", numbers[-1])  

# Adding elements
numbers.append(60)
print("After append:", numbers)

# Removing elements
numbers.remove(30)
print("After remove:", numbers)

# Iterating
for num in numbers:
    print("Value:", num)


import array
# Create an integer array
arr = array.array('i', [1, 2, 3, 4, 5])

# Access elements
print("First:", arr[0])
print("Last:", arr[-1])

# Append
arr.append(6)
print("After append:", arr)

# Insert
arr.insert(2, 99)
print("After insert:", arr)

# Remove
arr.remove(4)
print("After remove:", arr)


import numpy as np

# Create a NumPy array
arr = np.array([1, 2, 3, 4, 5])

# Basic operations
print("Array:", arr)
print("First element:", arr[0])
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Multiply all by 2:", arr * 2)

