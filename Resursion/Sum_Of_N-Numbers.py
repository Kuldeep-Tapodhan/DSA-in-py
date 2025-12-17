def sum_of_n_numers(n):
   if n==0:
       return 0
   else: return n+ sum_of_n_numers(n-1)

def productof_n_numbers(n):
    if n==0:
        return 1
    else:
        return n* productof_n_numbers(n-1) 
    
      
number=int(input("Enter a number: "))
print(sum_of_n_numers(number))   