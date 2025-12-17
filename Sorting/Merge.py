def mergearr(left,right):
    result=[]
    i=j=0
    while i <len(left) and j <len(right):
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    
    if i<len(left):
        while i<len(left):
            result.append(left[i])
            i+=1
    if j<len(right):
        while j<len(right):
            result.append(right[j])
            j+=1
    return result   

def merge_sort(lst):
    if len(lst)<=1:
        return lst
    mid=len(lst)//2
    left=merge_sort(lst[:mid])
    right=merge_sort(lst[mid:])
    return mergearr(left,right)


if __name__ == "__main__":
    sample_list = [38, 27, 43, 3, 9, 82, 10]
    print("Original list is:", sample_list)
    sorted_list = merge_sort(sample_list)
    print("Sorted list is:", sorted_list)        
    