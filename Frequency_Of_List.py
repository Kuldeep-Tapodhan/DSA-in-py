def frequency_of_list(lst):
    freq = {}
    for i in lst:
        if i in freq:freq[i] += 1
        else: freq[i] = 1
    return freq



print(frequency_of_list([1,2,2,3,4,4,4,5,1,1,2]))


list_a = [1, 5, 3, 2, 7, 4, 1, 9, 10, 2,
          6, 8, 5, 3, 7, 4, 1, 6, 9, 10,
          3, 2, 1, 7, 6, 5, 4, 9, 8, 10,
          2, 4, 6, 1, 5, 7, 3, 8, 9, 10]

list_b = [2, 4, 7, 1, 6, 5, 3, 8]

def frequency_of_elements(list_a, list_b):  
    freqe={}
    for i in list_b:
        count = 0
        for j in list_a:
            if i == j:
                count += 1
        freqe[i]=count
    return freqe      


def opitmized_frequency_of_elements(list_a, list_b):
    freq = frequency_of_list(list_a)
    result = {}
    for i in list_b:
        result[i] = freq.get(i, 0)
    return result

print(opitmized_frequency_of_elements(list_a, list_b))
print(frequency_of_elements(list_a, list_b))