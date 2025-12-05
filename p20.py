person = {
    'name': 'ali',
    'family': 'mohammadi',
    'age': 20
}

# how change key name key to firstname
# person.popitem()
x = person.pop('name')
person.update({'firstName': x})

print(person)
