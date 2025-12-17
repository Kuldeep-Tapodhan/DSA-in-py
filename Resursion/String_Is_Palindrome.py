
def stringispalindrome(s,start,end):
    if len(s)<=1:return True
    if start>=end:return True
    if s[start]!=s[end]:return False
    return stringispalindrome(s,start+1,end-1)

def stringispalindrome2(s):
    if len(s)<=1:return True
    if s[0]!=s[-1]:return False
    return stringispalindrome2(s[1:-1])


string=input("Enter a string: ")
print(stringispalindrome2(string))


string=input("Enter a string: ")
print(stringispalindrome(string,0,len(string)-1))
    