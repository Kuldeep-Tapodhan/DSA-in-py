from Remove_Duplication import remove_duplication



def merge_sorted_list_without_duplication(l1, l2):
    lst1 = remove_duplication(l1)
    lst2 = remove_duplication(l2)
    
    i, j = 0, 0
    result = []
    while i < len(lst1) and j < len(lst2):
        if lst1[i] < lst2[j]:
            result.append(lst1[i])
            i += 1
        elif lst1[i] > lst2[j]:
            result.append(lst2[j])
            j += 1
        else:
            # Both elements are equal, add one and advance both pointers
            result.append(lst1[i])
            i += 1  
            j += 1
            

    # Append remaining elements
    while i < len(lst1):
        result.append(lst1[i])
        i += 1
    while j < len(lst2):
        result.append(lst2[j])
        j += 1
    
    return result


if __name__ == "__main__":
    list1 = [1, 2, 2, 3, 5, 7, 8]
    list2 = [2, 3, 4, 4, 6, 7, 9]   
    print(merge_sorted_list_without_duplication(list1, list2))
