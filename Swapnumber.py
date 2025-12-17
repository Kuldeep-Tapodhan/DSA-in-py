
#Swap two numbers without using third variable

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
def swapnumber(a,b):
    a,b=b,a
    return a,b
print(swapnumber(a,b))


# Swap two numbers using third variable
# a=12
# b=43
# def swapnumber(a,b):
#    temp=a
#    a=b
#    b=temp
#    return a,b
# print(swapnumber(a,b))