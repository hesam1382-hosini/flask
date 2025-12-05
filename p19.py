# nested dictionary
persons = {
    1: {'name': 'ali', 'family': 'mohammadi', 'age': 20},
    2: {'name': 'reza', 'family': 'javadi', 'age': 30},
    3: {'name': 'amir', 'family': 'ebrahimi', 'age': 40}
}


# show name of second person
print(persons[2]['name'])


# delete name of thried person
del persons[3]['name']
print(persons)

# show all of data first person
print(persons[1])
