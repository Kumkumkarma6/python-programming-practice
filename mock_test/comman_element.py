l1=[2,3,5,3]
l2=[2,3,4]
common=[]
for i in l1:
    for j in l2:
        if i==j:
            if i not in common:
                common.append(i)

