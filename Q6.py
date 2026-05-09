"""Q6. Write a Python program to merge two lists, remove duplicate values, sort the final list in descending order,
and display only those numbers that are divisible by both 3 and 5.
"""

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

# Merge the lists
merged_list = list1 + list2

# Remove duplicate values
unique_list = list(set(merged_list))

# Sort in descending order
sorted_list = sorted(unique_list, reverse=True)

# Display numbers divisible by both 3 and 5
divisible_by_3_and_5 = [num for num in sorted_list if num % 3 == 0 and num % 5 == 0]

print("Numbers divisible by both 3 and 5:", divisible_by_3_and_5)


"""Output:
Numbers divisible by both 3 and 5: [15]
"""

