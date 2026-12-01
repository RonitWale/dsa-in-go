
import time, threading
def a():
    for i in range(5):
        print(i)
        time.sleep(1)
        
def b():
    for j in range(6):
        print(j)
        time.sleep(1)


# a()
# b()

th1 = threading.Thread(target=a)
th2 = threading.Thread(target=b)

th1.start()
th2.start()

th1.join()
th2.join()

print("Done")