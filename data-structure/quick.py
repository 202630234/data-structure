# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[len(arr) // 2]
#     left = [x for x in arr if x < pivot]
#     middle = [x for x in arr if x == pivot]
#     right = [x for x in arr if x > pivot]
#     return quick_sort(left) + middle + quick_sort(right)

def quick_sort2(arr):
    n=len(arr)
    if len(arr) <= 1:
        return arr
    pivot = arr[n // 2]
    left,right=[],[]
    for num in arr:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
    return quick_sort2(left) + [pivot] + quick_sort2(right)

data = [145,120,10 ,74,155]