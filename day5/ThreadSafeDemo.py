import threading
import time

num = 0
r_lock = threading.RLock()


def add_():
    global num
    for i in range(1000000):
        r_lock.acquire()
        num += i
        r_lock.release()


def del_():
    global num
    for i in range(1000000):
        # r_lock.acquire()
        # num -= i
        # r_lock.release()
        with r_lock:
            num -= 1


# add_()
# del_()
# print(num)


t1 = threading.Thread(target=add_)
t2 = threading.Thread(target=del_)
t1.start()
t2.start()

# 为了让他们执行完成
t1.join()
t2.join()
print(num)
