'''
Q. Given a list, move all zeros to the end without changing 
the relative order of non-zero elements.

'''
'''
l = [0, 10, 0, 20, 30, 0, 40]
l1=[]
for i in l:
    if i!=0:
        l1.append(i)
for i in l:
    if i==0:
        l1.append(i)
print(l1)'''

l = [0, 0, 5, 0, 8, 0, 2]
j=0
for i in range(len(l)):
    if l[i]!=0:
        l[j],l[i]=l[i],l[j]
        j+=1
print(l)
