from multiprocessing import Process, Pool, Manager
import os
import time

nums = [11, 22]


def work1(*args):
    """子进程要执行的代码"""
    print("in 子进程_1 read pid=%d ,初始列表=%s" % (os.getpid(), args[0].get()))
    # for p in range(3):
    #     nums.append(p)
    #     time.sleep(p)
    #     print("in 子进程_1 pid=%d ,nums=%s" % (os.getpid(), nums))


def work2(*args):
    """子进程要执行的代码"""
    print("in 子进程_2 write pid=%d " % (os.getpid()))
    args[0].put(args[1])


if __name__ == '__main__':
    # p1 = Process(target=work1)
    # p1.start()
    # p1.join()
    #
    # p2 = Process(target=work2)
    # p2.start()
    po = Pool(3)
    q = Manager().Queue()
    for j in range(0, 10):
        po.apply_async(work2, (q, j))
    time.sleep(1)
    for i in range(0, 10):
        po.apply_async(work1, (q, i))
        # po.apply(work1,(i,)) #同步执行 会使得主进程阻塞
    po.close()  # 关闭进程池，关闭后po不再接收新的请求
    po.join()  # 等待po中所有子进程执行完成，必须放在close语句之后
    print(q)
