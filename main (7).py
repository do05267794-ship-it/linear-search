import random

listA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

search_num = random.randint(1, 10)
def linearsearch(list, target):
    #goes through each element in the list and compares each one to the target value
    for i in range(len(list)):
        if list[i] == target:
            return i
    return None

linear_result = linearsearch(listA, search_num)
print(f"Searching for {search_num} in listA")
if linear_result is not None:
    print(f"Linear Search: Element found at index {linear_result}")
else:
    print("Linear Search: Element not found")
