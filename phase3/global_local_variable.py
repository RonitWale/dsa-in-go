x = 10
def show():
    y = 5
    x = 9
    print(f"Inside fn: x: {x}")
    print(f"Inside fn: y: {y}")
show()
print(f"Outside fn: x: {x}")


x1 = 0
def update_count():
    global x1 # local fn as global fn
    x1 += 1
    print(f"Inside fn: x1: {x1}")
update_count()
print(f"Outside fn: x1: {x1}")
update_count()
print(f"Outside fn: x1: {x1}")
update_count()
print(f"Outside fn: x1: {x1}")