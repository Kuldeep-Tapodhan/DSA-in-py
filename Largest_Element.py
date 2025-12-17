def largest_element(arr):
    if len(arr) == 0:
        return None  # Handle empty array case
    max_elem = arr[0]
    for i in arr:
        if i > max_elem:
            max_elem = i
    return max_elem


if __name__ == "__main__":
    sample_list = [12, 35, 1, 10, 34, 1]
    result = largest_element(sample_list)
    if result is not None:
        print("The largest element is:", result)
    else:
        print("The array is empty.")