list1=[1,2,3,4,5,6]
print(list1[-1])
print("Reversed list is:")
for i  in range(len(list1)-1,0,-1):
    print(list1[i],end=" ")
    
    
import numpy as np
list2=np.array([1,2,3,4,5,6])
print("\nReversed list using numpy is:")
print(np.flip(list2))    