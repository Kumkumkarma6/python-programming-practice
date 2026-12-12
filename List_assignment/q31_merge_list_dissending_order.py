# Suppose X. Y, Z are arrays of integers of size M, N, and M + N respectively.
#  The numbers in array X and Y appear in descending order.
#  Write a java program to produce third array Z by merging arrays X and Y in descending order. 

x=[7,5,3,2,1]
y=[9,8,6,1]
z=[]
i=0
j=0
for k in range(len(x)+len(y)):
    if i<len(x) and j<len(y):
            if x[i]>y[j]:
               z.append (x[i])
               i+=1
            else:
                z.append(y[j])
                j+=1
    elif i<len(x):
        z.append(x[i])
        i+=1
    else:
        z.append(y[j])
        j+=1
print(z)
        
                 
        
         

