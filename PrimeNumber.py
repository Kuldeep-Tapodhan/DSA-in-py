
# prime number check basic way
number=int(input("Enter a number: "))
for i in range(2,number/2):
    if number%i==0:
        print("Not a prime number")
        break
else:
    print("Prime number")       
    
# prime number check optimized way
number=int(input("Enter a number: "))
if number>1:
    for i in range(2,int(number**0.5)+1):
        if number%i==0:
            print("Not a prime number")
            break
    else:
        print("Prime number")
else:
    print("Not a prime number")    
    


# prime number in most optimized way
import math
number = int(input("Enter a number: "))

if number <= 1:
    print("Not a prime number")
else:
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            print("Not a prime number")
            break
    else:
        print("Prime number")
    
    