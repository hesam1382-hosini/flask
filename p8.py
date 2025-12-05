myList = [100, 200, 300, 100, 200, 100]
list2 = []

for i in myList:
    if i not in list2:
        list2.append(i)

myList = list2
print(myList)
