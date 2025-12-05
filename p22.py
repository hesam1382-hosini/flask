persons = {
    1: {'name': 'ali', 'family': 'mohammadi', 'age': 20},
    2: {'name': 'reza', 'family': 'javadi', 'age': 30},
    3: {'name': 'amir', 'family': 'ebrahimi', 'age': 40},
    4: {'name': 'hamid', 'family': 'hosseini', 'age': 50},
    5: {'name': 'ebrahim', 'family': 'hassani', 'age': 70},
}

for key, value in persons.items():
    if persons[key]['age'] > 30:
        print(persons[key]['name'])
