def factor_of_number(n):
    factors=[]
    for i in range(1,(n//2)+1):
        if n%i==0:
            factors.append(i)
    else:
        factors.append(n)        
    return factors        


def optimized_factor_of_number(n):
    factors=[]
    for i in range(1,int(n**0.5)+1):
        if n%i==0:
            factors.append(i)
            if i != n//i:
                factors.append(n//i)
    factors.sort()
    return factors


print(optimized_factor_of_number(int(input("Enter a number: "))))
print(factor_of_number(int(input("Enter a number: "))))