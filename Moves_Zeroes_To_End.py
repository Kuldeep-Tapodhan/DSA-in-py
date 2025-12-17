def moveszero(lst):
    n = len(lst)
    fn = 0
    sn = 1

    for i in range(n):
        if sn >= n:
            break
        
        if lst[fn] != 0 and lst[sn] != 0:
            fn += 1
            sn += 1
        elif lst[fn] == 0 and lst[sn] != 0:
            lst[fn], lst[sn] = lst[sn], lst[fn]
            fn += 1
            sn += 1
        else: 
            sn += 1

    return lst

lst = [0, 1, 0, 3, 12] 
print(moveszero(lst)) 
