def insertion_sort(lst):
    n=len(lst)
    for i in range(1,n):
        key=lst[i]
        j=i-1
        while j>=0 and lst[j]>key:
            lst[j+1]=lst[j]
            j-=1
        lst[j+1]=key
    return lst

if __name__ == "__main__":
    sample_list = [12, 11, 13, 5, 6]
    sorted_list = insertion_sort(sample_list)
    print("Sorted list is:", sorted_list)
    