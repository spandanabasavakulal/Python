keys = ["name", "age", "city"]
values = ["Robin", 30, "New York"]
d = {}
d.update({k: v for k, v in zip(keys, values)})
print(d)