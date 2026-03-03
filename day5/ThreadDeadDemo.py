import threading
import time

r_lock1 = threading.RLock()
r_lock2 = threading.RLock()


class MyThread1(threading.Thread):
    def run(self):
        r_lock1.acquire()
        print("t1 lock1 上锁成功")
        time.sleep(1)
        r_lock2.acquire()
        print("t1 lock2 上锁成功")
        r_lock2.release()
        r_lock1.release()


class MyThread2(threading.Thread):
    def run(self):
        r_lock2.acquire()
        print("t2 lock2 上锁成功")
        time.sleep(1)
        r_lock1.acquire()
        print("t2 lock1 上锁成功")
        r_lock1.release()
        r_lock2.release()


if __name__ == '__main__':
    envent_day = "1"
    print(envent_day)
    if envent_day == '2024-05-01':
        print("true")
    else:
        print("false")
