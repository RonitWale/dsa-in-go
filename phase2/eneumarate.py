"""
enumarate() is a built in function ads a counter(index) to an iterabale(like a list, string or tuple), 
and returns it as an enumarate object which can be looped through


iterable: any iterable like list, string , tuple
start: the starting index

enumerate(iterable, start=0)
"""

fruits = ["banana", "apple", "orange", "pumpkin"]

for val in enumerate(fruits, start=0):
    print(val)
