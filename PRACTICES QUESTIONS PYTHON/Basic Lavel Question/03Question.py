#Q-Write a program to remove duplicates from a list.

numbers = [1,2,3,4 ,4,5,5,6]

removed_Number =  list(set(numbers))  # remove duplicates by converting to set, then back to list

print("original list",numbers)
print("List after removing dublicates:",removed_Number)


