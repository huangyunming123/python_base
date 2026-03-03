import threading
import time


def work1():
    while True:
        print("任务1...")
        time.sleep(2)


def work2():
    while True:
        print("任务2...")
        time.sleep(2)


# work1()
# work2()

# 使用线程来执行
t1 = threading.Thread(target=work1)
t2 = threading.Thread(target=work2)

t1.start()
t2.start()
