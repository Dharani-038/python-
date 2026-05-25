#count even and odd numbers
'''numbers=[1,2,3,4,5,6,7,8,9]
even=0
odd=0
for num in numbers:
    if num%2==0:
        even +=1
    else:
        odd +=1
print("even numbers:",even)
print("odd numbers:",odd)'''

#remove duplicate elements
'''numbers=[1,2,3,4,3,5,6,8,9]
unique =list(set(numbers))
print(unique)'''

#reverse a list without using reverse()

'''s=[1,2,3,4,5,6]
reversed_list=s[::-1]
print(reversed_list)'''

#check whether an element exists in a list
'''s=[11,12,12,14,15]
element=14
if element in s:
    print('element found')
else:
    print('element not found')'''


#find the second largest element
'''s=[10,20,30,40,50]
s.sort()
print("second largest number=", s[-2])'''

#merge two list into one
'''list1=[1,2,3]
list2=[4,5,6]
merged_list = list1 + list2
print(merged_list)'''

#sort a list in ascending and decending order
'''s=[5,1,4,2,3]
s.sort()
print("ascending order=",s)
s.sort(reverse=True)
print("descending order=",s)'''

#create a list of squares
'''s=[1,2,3,4,5,6]
squares=[]
for num in s:
    squares.append(num * num)
print(squares)'''
