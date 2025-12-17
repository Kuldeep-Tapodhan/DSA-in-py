def char_frequency(s):
    freq = {}  # dictionary to store frequency
    
    for char in s:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    
    return freq

# Example
string = "hello world"
print(char_frequency(string))
