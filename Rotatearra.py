def rotate_array_by_one_place(lst):
    n=len(lst)
    if n<=1:
        return lst
    temp=lst[0]
    for i in range(1,n):
        lst[i-1]=lst[i]
    
    lst[n-1]=temp
    return lst


def rotate_array_n_times(lst, k):
    for _ in range(k):
        rotate_array_by_one_place(lst)
    return lst



def rotate_array(lst, k):
    n = len(lst)
    k = k % n  # handle cases where k > n
    return lst[k:] + lst[:k]

if __name__=="__main__":
    lst=[1, 2, 3, 5, 8, 9]
    print(lst)
    print(rotate_array_by_one_place(lst))
    