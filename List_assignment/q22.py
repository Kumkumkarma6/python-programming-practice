'''
python program to find nearest lesser and greater element in array
Given an array of N elements and we have to find nearest lesser and nearest greater element using C program.
Example:
    Input:
    Enter the number of elements for the arrray : 3  
 
    Enter the elements for array_1.. 
    array_1[0] : 1
    array_1[1] : 2 1
    array_1[2] : 3   
 
    Enter the number : 2 
 
    Output:
    Element lesser than 2 is : 1 
    Element greater than 2 is : 3
'''
a=[10,5,8,12,3]
target=int(input("enter the target"))
lesser=None
greater=None
for i  in a:
    if i<target:
        if lesser is None or i>lesser:
            lesser=i
    elif i>target:
        if greater is None or i<greater:
            greater=i
print(lesser)
print(greater)

