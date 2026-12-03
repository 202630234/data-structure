def find_min(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i
    return min_idx



test_arr = [5, 3, 8, 1, 4]
# test_arr = [55,88,33,77,]
foo_index = find_min(test_arr)
print("minimum value:","index=",str(foo_index) + ",value=",str(test_arr[foo_index]))