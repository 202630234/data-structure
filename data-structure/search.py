def linear_search(arr, target):
    position = -1
    size = len(arr)
    for i in range(size):
        if arr[i] == target:
            position = i
            print("target value found at index:", position)
            break
    print()
    return position

data = [10, 20, 30, 40, 50]
target_value = 0

target_value = int(input("Enter the target value to search: "))
position = linear_search(data, target_value)
if position == -1:
    print(target_value,"not found in the array.")
else:
    print(target_value,"found at index",position)

def binary_search(arr, target):
    pos = -1
    start = 0
    end = len(arr) - 1
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == target:
            pos = mid
            break
        elif arr[mid] < target:
            start = mid + 1
        else:
            end = mid - 1
    return pos

print("Binary Search Example:")
data=[10, 20, 30, 40, 50]
target1 = 0
target1 = int(input("Enter the target value to search: "))
position = binary_search(data, target1)
if position == -1:
    print(target1,"not found in the array.")
else:
    print(target1,"found at index",position)
