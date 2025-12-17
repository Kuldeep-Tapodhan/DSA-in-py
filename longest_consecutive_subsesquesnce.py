def longest_consecutive_subsequence(arr):
    num_set = set(arr)
    longest_streak = 0

    for num in arr:
        if num - 1 not in num_set:
            current_num = num
            current_streak = 1

            while current_num + 1 in num_set:
                current_num += 1
                current_streak += 1

            longest_streak = max(longest_streak, current_streak)

    return longest_streak


if __name__ == "__main__":
    arr = [100, 4, 200, 1, 3, 2]
    print("Length of the longest consecutive subsequence is:",
          longest_consecutive_subsequence(arr))