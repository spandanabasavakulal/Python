from operator import itemgetter
d = [
    {"name": "Nandini", "age": 20},
    {"name": "Manjeet", "age": 20},
    {"name": "Nikhil", "age": 19}
]
print("Sorted by age and name: ", sorted(d, key=itemgetter('age', 'name')))
