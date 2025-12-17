# print 1 to n
def print1ton(n):
  if n==0:
    return 0
  print1ton(n-1)
  print(n)  
print1ton(10)  

# print n to 1
def printnton(n):
  if n==0:
    return 0
  print(n)  
  printnton(n-1)

printnton(10)
print1ton(10)
  