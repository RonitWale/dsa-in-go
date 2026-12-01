'''
random()-> Generate random data
'''
import random

print(random.random()) # any value b/w 0 to 1

print(random.randint(10,20))
print(random.choice([8,3,2,4,5,1]))


'''
math -> math module 
'''
import math

print(math.sqrt(64))
print(math.pow(2,3))

print(max(2,3))


'''
datetime-> working with date and time
'''
from datetime import datetime, timedelta
print(datetime.now())
# print(datetime.isoformat()) #convert string to date time
print(datetime.now().strftime("%d/%m/%Y, %H:%M:%S"))


import requests
google = requests.get("https://www.google.com")
print(google.status_code, google.json())

