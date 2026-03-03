import time
from queue import Queue

import requests
import redis
import pymongo
import threading

"""
queue = Queue()
queue.put(1)
# 当queue 的计数器为0  join方法不堵塞  put 方法会让计数器+1
# task_done 会使计数器-1
print(queue.get())
queue.task_done()
queue.join()
"""


class MovieInfo:
    url = 'https://pcw-api.iqiyi.com/search/recommend/list?channel_id=2&data_type=1&mode=11&page_id={}&ret_num=48&session=b64d98ef0f9df51fbe2f9b8ccd834926&three_category_id=15;must'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
    }
    def __init__(self):
        self.client = pymongo.MongoClient()
        self.collection = self.client['movie']['info_3']
        self.url_queue = Queue()
        self.response_queue = Queue()
        self.save_queue = Queue()

    def get_url(self):
        for page in range(1, 6):
            self.url_queue.put(self.url.format(page))

    def get_movie_info(self):
        while True:
            url = self.url_queue.get()
            response = requests.get(url, headers=self.headers).json()
            self.response_queue.put(response)
            self.url_queue.task_done()

    def parse_data(self):
        while True:
            json_response = self.response_queue.get()
            info_list = json_response['data']['list']
            for item in info_list:
                dict_data = dict()
                dict_data['name'] = item['name']
                dict_data['description'] = item['description']
                dict_data['playUrl'] = item['playUrl']
                self.save_queue.put(dict_data)
            self.response_queue.task_done()

    def save_data(self):
        while True:
            item = self.save_queue.get()
            print(item)
            self.collection.insert_one(item)
            self.save_queue.task_done()

    def main(self):
        # 每个方法创建一个线程对象
        thread_list = list()
        url_thread = threading.Thread(target=self.get_url)
        thread_list.append(url_thread)
        # 创建三个线程对象
        for _ in range(3):
            thread_movie = threading.Thread(target=self.get_movie_info)
            thread_list.append(thread_movie)
        # 创建一个线程对象用于数据提取XXXXXXXXXX
        response_thread = threading.Thread(target=self.parse_data)
        thread_list.append(response_thread)
        # 创建一个线程用于数据保存
        save_thread = threading.Thread(target=self.save_data)
        thread_list.append(save_thread)
        for obj in thread_list:
            obj.setDaemon(True)
            obj.start()
        for queue in [self.url_queue, self.response_queue, self.save_queue]:
            queue.join()


if __name__ == '__main__':
    info = MovieInfo()
    info.main()
    var = info.collection
    url = info.url
    info.parse_data()
