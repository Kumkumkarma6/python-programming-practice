# Suppose A, B, C are arrays of integers of size M, N, and M + N respectively. 
# The numbers in array A appear in ascending order while the numbers in array B appear in descending order. 
# Write a java progtam to produce third array C by merging arrays A and B in ascending order. .
A=[1,10,20,30,40]
B=[90,80,60,50,5]
C=[]
i=0
j=len(B)-1
for k in range(len(A)+len(B)):
    if i<len(A) and j>=0:
        if A[i]<=B[j]:
            C.append(A[i])
            i+=1
        else:
            C.append(B[j])
            j-=1
    elif i<len(A):
        C.append(A[i])
        i+=1
    else:
        C.append(B[j])
        j-=1
print(C)

