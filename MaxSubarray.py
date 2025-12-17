def maxsubarray(lst):
    n=len(lst)
    max_sum=float('-inf')
    for i in range(n):
        current_sum=0
        for j in range(i,n):
            current_sum+=lst[j]
            if current_sum>max_sum:
                max_sum=current_sum
    return max_sum



def optimal_maxsubarray(lst):
    max_sum=float('-inf')
    current_sum=0
    for num in lst:
        current_sum+=num
        if current_sum>max_sum:
            max_sum=current_sum
        if current_sum<0:
            current_sum=0
    return max_sum

if __name__ == "__main__":
    arr = [-2,1,-3,4,1,2,1,-5,4]
    print("Maximum subarray sum is:", maxsubarray(arr))  # Output: 6
    print("Optimal maximum subarray sum is:", optimal_maxsubarray(arr))  # Output: 6