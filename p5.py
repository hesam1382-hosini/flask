myList = [100, 20, 35, 56, 1000, 207]

tuple2 = (i for i in myList if i % 2 == 0)

# print(list(tuple2))
# print(tuple(tuple2))
# print(set(tuple2))

for i in tuple2:
    print(i)
