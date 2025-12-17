
def reversearray(start,end,arr):
    if start>=end:
        return
    arr[start],arr[end]=arr[end],arr[start]
    reversearray(start+1,end-1,arr)

lst=[1,2,3,4,5,6,7,8,9]
print(lst)
reversearray(0,len(lst)-1,lst)
print(lst)
    