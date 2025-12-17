def issorted(lst):
    n=len(lst)
    for i in range(1,n):
        if lst[i-1]>lst[i]:
            return False
    return True
lst=[1,2,765,34,342,8,5,2,3,5,37,64]
l2=[1,2,3,4,5,6,7,8,9]
print(issorted(lst))   
print(issorted(l2)) 