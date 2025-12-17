def findMaxConsecutiveOnes(nums):
    count = 0
    max_count = 0
    for num in nums:
        if num == 1:
            count += 1
            if count > max_count:
                max_count = count
        else:
            count = 0
    return max_count


if __name__ == "__main__":
    nums = [1, 1, 0, 1, 1, 1,0,0,1,1,1,1,1,1]
    result = findMaxConsecutiveOnes(nums)
    print(result)
