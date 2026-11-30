'''
A lambda function is a small anonymous function defined using the lambda keyword.
It's used when you need a simple function for a short period and dont want to formally define it with def
'''
add = lambda x,y: x+y
print(add(3,4))

from functools import reduce
import nameismain
# sorted , map, filter , reduce
data = [(1,4),(2,1),(3,5)]

result = sorted(data, key= lambda x: x[1])
print(result)

nums = [1,2,3,4,5]
mappings = map(lambda x : x * 2, nums)
print(list(mappings))

filterred = filter(lambda x: x%2 != 0, nums)
print(list(filterred))

reduced = reduce(lambda x,y: x + y, nums)
print(reduced)