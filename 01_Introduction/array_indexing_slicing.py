import numpy as np

#Creating a NumPy array
numbers = np.array([10, 20, 30, 40, 50, 60])

#Accessing elements using indexing
print("First element:", numbers[0])
print("Third element", numbers[2])

#Accessing elements using negative indexing
print("Last element:", numbers[-1])
print("Second last element:", numbers[-2])

#Accessing multiple elements using slicing
print("First Three elements:", numbers[0:3])
print("Middle elements:", numbers[2:5])

#Accessing elements with a step
print("Every Second Element:", numbers[::2])