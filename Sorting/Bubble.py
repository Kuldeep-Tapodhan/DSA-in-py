def bubble_sort(lst):
    n=len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j+1]<lst[j]:
                lst[j+1],lst[j]=lst[j],lst[j+1] 
    return lst




if __name__ == "__main__":
    sample_list = [64, 34, 25, 12, 22, 11, 90]
    sorted_list = bubble_sort(sample_list)
    print("Sorted list:", sorted_list)