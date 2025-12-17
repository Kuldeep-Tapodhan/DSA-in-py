from Extraction_of_Digit import countdigit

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