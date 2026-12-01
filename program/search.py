def linear_search(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i
    return -1


def binary_search(a, target):
    left = 0
    right = len(a) - 1
    while left <= right:
        mid = (left + right) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def recursive_search(a, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if a[mid] == target:
        return mid
    if a[mid] < target:
        return recursive_search(a, target, mid + 1, right)
    return recursive_search(a, target, left, mid - 1)
