def quicksort(arr):
    if len(arr) <= 1:
        return arr
    el = arr[len(arr) // 2]
    left = [x for x in arr if x < el]
    middle = [x for x in arr if x == el]
    right = [x for x in arr if x > el]
    return (quicksort(left) + middle + quicksort(right))