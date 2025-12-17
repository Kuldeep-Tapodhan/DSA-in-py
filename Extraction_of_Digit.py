
def countdigit(n):
    count=0
    while n>0:
        n=n//10
        count+=1
    return count

def reversenumber(n):
    rev=0
    while n >0:
        digit=n%10
        rev=rev*10 + digit
        n=n//10
    return rev  


def palindrome(n):
    if n==reversenumber(n):
        return True
    else:
        return False
    
def armstrong(n):
    sum=0
    order=countdigit(n)
    temp=n
    while temp>0:
        digit=temp%10
        sum+=digit**order
        temp=temp//10
    if sum==n:
        return True
    else:
        return False           

print(reversenumber(1234))
print(palindrome(1211))
print(armstrong(152))
