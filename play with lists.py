l=[4,5,1,2,9,7,10,8]
print("Original list:",l)
count=0
for i in l:
    count+=i
avg=count/len(l)
print("sum of list:",count)
print("average of list:",avg)
l.sort()
print("smallest number in the list:",l[0])
print("largest number in the list:",l[-1])