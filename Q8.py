"""Q8. Write a Python program to perform union, intersection, symmetric difference, and subset operations on two
sets entered by the user.
"""
# Get input from the user for two sets
set1_input = input("Enter the first set of elements (comma-separated): ")
set2_input = input("Enter the second set of elements (comma-separated): ")
# Convert the input strings to sets
set1 = set(set1_input.split(","))
set2 = set(set2_input.split(","))
# Perform set operations
union = set1.union(set2)
intersection = set1.intersection(set2)
symmetric_difference = set1.symmetric_difference(set2)
is_subset = set1.issubset(set2)
# Display the results
print("Union:", union)
print("Intersection:", intersection)
print("Symmetric Difference:", symmetric_difference)
print("Is the first set a subset of the second set?", is_subset)

"""Output: 
Enter the first set of elements (comma-separated): 1,2,3
Enter the second set of elements (comma-separated): 3,4,5
Union: {'1', '2', '3', '4', '5'}
Intersection: {'3'}
Symmetric Difference: {'1', '2', '4', '5'}
Is the first set a subset of the second set? False
"""