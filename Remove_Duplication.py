def remove_duplication(lst):
    n=len(lst)
    if n<=1:
        return lst
    
    uniq=0
    for i in range(1,n):
        if lst[i]!=lst[uniq]:
            uniq+=1
            lst[uniq]=lst[i]
    
    
    return lst[:uniq+1]        


if __name__=="__main__":
    lst=[1, 2, 2, 3, 3, 5, 5, 8, 8, 9]
    print(lst)
    print(remove_duplication(lst))