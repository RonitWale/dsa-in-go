'''
Exception handling in pyton is a way to gracefully manage runtime errors without crashing the program. It allows you to "catch" errors and handle them using try-except block
'''

try:
    result = 10 / 0
    print(result)
except TypeError:
    print("passing the type error")
except ZeroDivisionError: 
    print("Not divisible by 0")
    raise ValueError("Value error")
finally: 
    print("Program ends here with some important logic")

'''
try except and else ,else executed when no error occured
'''