def partition(lst, low, high):
    pivot = lst[low]
    i = low + 1
    j = high

    while i <= j:
        while i <= j and lst[i] <= pivot:
            i += 1
        while i <= j and lst[j] > pivot:
            j -= 1
        if i < j:
            lst[i], lst[j] = lst[j], lst[i]

    lst[low], lst[j] = lst[j], lst[low]
    return j


def quick_sort(lst, low, high):
    if low < high:
        pi = partition(lst, low, high)
        quick_sort(lst, low, pi - 1)
        quick_sort(lst, pi + 1, high)


if __name__ == "__main__":
    lst = [10, 7, 8, 9, 1, 5]
    print("Original list:",list)
    quick_sort(lst, 0, len(lst) - 1)
    print("Sorted list:", lst)
