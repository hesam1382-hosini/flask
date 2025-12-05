myList = [100, 20, 35, 56, 1000, 207]
# list2 = []
# for i in myList:
#     if i % 2 == 0:
#         list2.append(i)
list2 = [i for i in myList if i % 2 == 0]
print(list2)
