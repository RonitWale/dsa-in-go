"""
Recursion is a prohramming technique where a function calls itself in order to solve a smaller instance of the same problem


def recursive_function(parameters):
    if base_case:
        return result
    else:
        return recursive_function(smaller_input)

"""


def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)
print(factorial(6))


def fibanocci(n):
    if n == 0 :
        return 0
    if n == 1 or n == 2:
        return 1
    return fibanocci(n-1) + fibanocci(n-2)

print(fibanocci(6))