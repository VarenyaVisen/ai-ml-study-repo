# Note -  Binray search only works when your list is in sorted order 
# In python arrays are called lists
def binary_search(arr, item):

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high)//2
        guess = arr[mid]

        if guess == item:
            return mid
        elif guess > item:
            high = mid - 1
        else:
            low = mid + 1
    return None

my_list = [1,3,5,7,9]

print(f"The index of the requested item is: {binary_search(my_list,3)}")