from multiprocessing.context import Process
from queue import Queue

import pymongo
import requests

'''
进程之间数据不共享  需要通过队列来判断
pymongo 内部有线程锁对象 无法被序列化

'''


class MovieInfo:
    url = 'https://pcw-api.iqiyi.com/search/recommend/list?channel_id=2&data_type=1&mode=11&page_id={}&ret_num=48&session=b64d98ef0f9df51fbe2f9b8ccd834926&three_category_id=15;must'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
    }
    client = pymongo.MongoClient()
    collection = client['movie']['info_4']

    def __init__(self):
        # 创建网址队列 响应数据队列 保存数据队列
        self.url_queue = Queue()
        self.response_queue = Queue()
        self.saveData_queue = Queue()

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
            response = self.response_queue.get()
            movie_info = response['data']['list']
            for movie in movie_info:
                item = dict()
                item['name'] = movie['name']
                item['description'] = movie['description']
                item['playUrl'] = movie['playUrl']
                self.saveData_queue.put(item)
            self.response_queue.task_done()

    def save_data(self):
        while True:
            insert_data = self.saveData_queue.get()
            self.collection.insert_many(insert_data)
            self.saveData_queue.task_done()

    def main(self):
        process_list = list()
        url_process = Process(target=self.get_url)
        url_process.start()
        # process_list.append(url_process)
        # for _ in range(1, 3):
        #     movie_info_process = Process(target=self.get_movie_info)
        #     process_list.append(movie_info_process)

        # parse_data_process = Process(target=self.parse_data)
        # process_list.append(parse_data_process)

        # save_data_process = Process(target=self.save_data)
        # process_list.append(save_data_process)

        # for p in process_list:
        #     p.daemon = True
        #     p.start()

        for que in [self.url_queue, self.response_queue, self.saveData_queue]:
            que.join()
        print('主进程退出')


if __name__ == '__main__':
    info = MovieInfo()
    info.main()
