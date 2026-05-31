# ============================================================
#   Lab 4 — Sorting and Searching of Student IDs
#   Concept: Bubble Sort, Selection Sort, Linear Search, Binary Search
# ============================================================

def bubble_sort(ids):
    """Sort list using Bubble Sort algorithm."""
    arr = ids.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def selection_sort(ids):
    """Sort list using Selection Sort algorithm."""
    arr = ids.copy()
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def linear_search(ids, target):
    """Search for target using Linear Search."""
    for i in range(len(ids)):
        if ids[i] == target:
            return i, len(ids[:i+1])   # index, steps scanned
    return -1, len(ids)


def binary_search(sorted_ids, target):
    """Search for target using Binary Search (requires sorted list)."""
    low, high, steps = 0, len(sorted_ids) - 1, 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if sorted_ids[mid] == target:
            return mid, steps
        elif sorted_ids[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps