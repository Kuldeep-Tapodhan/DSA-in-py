def missing_number(lst):
    n = len(lst)
    expectedsum = n * (n + 1) / 2
    realsum = 0
    for i in lst:
        realsum += i
    return int(expectedsum - realsum)

if __name__ == "__main__":
    lst = [0,1, 3, 4]
    print(missing_number(lst))
