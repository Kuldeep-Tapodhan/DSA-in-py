def linear_search(lst, key):
    n = len(lst)
    for i in range(n):
        if key == lst[i]:
            return i
    return -1

if __name__ == "__main__":
    lst = [10, 50, 30, 70, 80, 20, 90, 40]
    key = 30
    result = linear_search(lst, key)
    print("Index:",result)
