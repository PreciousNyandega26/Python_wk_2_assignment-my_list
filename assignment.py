# Empty list.
my_list = []
# Append items to the list.
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# Print the list.
print(my_list)
# Output: [10, 20, 30, 40]
#Insert the value 15 at the second position in the list.
my_list.insert(1, 15)
# Print the updated list.
print(my_list)
# Output: [10, 15, 20, 30, 40]
# Extend my list with another list: [50,60,70].
my_list = [10, 15, 20, 30, 40]
print( "list1:", my_list)
new_list = [50, 60, 70]
print("list2:", new_list)
#Join the two lists.
my_list.extend(new_list)
print("list after append:", my_list)
# Output: [10, 15, 20, 30, 40, 50, 60, 70]
#Remove the last element from my list.
#Deleting the last element.
del my_list [-1]
print(my_list)
# Output: [10, 15, 20, 30, 40, 50, 60]
#sort my_list in ascending order.
my_list.sort("ascending order")
print(my_list)
# Output: [10, 15, 20, 30, 40, 50, 60]
#finding and printing the index of the value 30 in my_list.
my_list = [10, 15, 20, 30, 40, 50, 60]
print(my_list [3])
# Output: 30



