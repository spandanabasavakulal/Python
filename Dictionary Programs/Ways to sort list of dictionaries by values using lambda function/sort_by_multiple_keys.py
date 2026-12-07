dic = [
    {"name": "Harry", "age": 20},
    {"name": "Robin", "age": 20},
    {"name": "Kevin", "age": 19}
]
print("\nSorted by age and name: ")
print(sorted(dic, key=lambda x: (x['age'], x['name'])))
