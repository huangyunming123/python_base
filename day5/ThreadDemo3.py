import threading
import time

"""
def test():
    time.sleep(1)
    print("start demo3")


t1 = threading.Thread(target=test)
t1.setDaemon(True)
t1.start()
# t1.join()
print("zzz")
print(threading.current_thread().getName())
print(t1.getName())
"""


class ThreadDemo(threading.Thread):
    def __init__(self, url):
        # 如果构造方法有改动 需要调用一下父类的构造函数
        super().__init__()
        self.url = url

    # 注意方法只能是run()
    def run(self):
        print("继承实现多线程。。。", self.url)


demo = ThreadDemo("www")
demo.start()
