import threading

import requests


class ThreadEasyPC2(threading.Thread):

    def __init__(self, url):
        #  子类如果重写初始化函数 必须调用父类的初始化函数
        super().__init__()
        self.url = url

    def run(self):
        content = requests.get(self.url).content
        file_name = self.url.rsplit('/')[-1]
        with open("/Users/pengpei/Downloads/"+file_name, 'wb') as f:
            f.write(content)
            print('下载完成')


url_list = [
    'http://pic.bizhi360.com/bbpic/98/10798.jpg',
    'http://pic.bizhi360.com/bbpic/92/10792.jpg',
    'http://pic.bizhi360.com/bbpic/86/10386.jpg'
]
for i in url_list:
    pc_ = ThreadEasyPC2(i)
    pc_.start()
