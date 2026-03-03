import os
import time
from multiprocessing.context import Process


def run_proc(*args, **kwargs):
    while True:
        print("执行当前子进程 id = %d" % os.getpid())
        print(args)
        print(kwargs)
        time.sleep(1)


if __name__ == '__main__':
    process = Process(target=run_proc, args=("daemon1", 15), kwargs={"ccc": 123})
    process.start()
    while True:
        print("当前任务被主进程运行 id = %d" % os.getpid())
        time.sleep(1)
