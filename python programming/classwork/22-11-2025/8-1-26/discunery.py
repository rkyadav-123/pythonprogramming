d = {1:"hello", 2:"hwllo1", 3:"python"}
print(d.get(1))
print(d.items())
print(d.values())
print(d.keys())
d.update({4:"java",5:"php"})
print(d)

d.pop(2)
print(d)

d.popitem()
print(d)
