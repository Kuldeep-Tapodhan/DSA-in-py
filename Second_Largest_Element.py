def second_largest_element(arr):
    if len(arr) < 2:
        return None  # Not enough elements
    
    first = second = float('-inf')
    
    for i in arr:
        if i > first:
            second = first
            first = i
        elif i > second and i != first:
            second = i
    
    return second if second != float('-inf') else None





if __name__ == "__main__":
    sample_list = [12, 35, 1, 10, 34, 1]
    result = second_largest_element(sample_list)
    if result is not None:
        print("The second largest element is:", result)
    else:
        print("There is no second largest element.")