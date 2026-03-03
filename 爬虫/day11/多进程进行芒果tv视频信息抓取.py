import hashlib
import time
from multiprocessing.context import Process
from multiprocessing import JoinableQueue
# 果您直接导入 multiprocessing.queues.Queue 并尝试实例化它，您将得到您所看到的错误。但是，如果您直接从 multiprocessing 导入它，它应该可以正常工作。

import pymongo
import requests
from redis import Redis


class mgTV:
    # 多进程中 对于数据库的初始化操作 需要作为类属性
    mongo_client = pymongo.MongoClient()
    collection = mongo_client['py_spider']['mg_movie']
    redis_client = Redis(host='localhost', port=6379, password='wjt666666.', db=0)


    def __init__(self):
        self.api_url = 'https://pianku.api.mgtv.com/rider/list/pcweb/v3'
        self.headers = {
            'User-Agent': "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        }
        self.param_queue = JoinableQueue()
        self.json_queue = JoinableQueue()
        self.content_queue = JoinableQueue()

    def get_url(self):
        for page in range(1, 3):
            params = {
                "allowedRC": "1",
                "platform": "pcweb",
                "channelId": "2",
                "pn": page,
                "pc": "80",
                "hudong": "1",
                "_support": "10000000",
                "kind": "19",
                "area": "10",
                "year": "all",
                "chargeInfo": "a1",
                "sort": "c2"
            }
            self.param_queue.put(params)

    def get_movie_info(self):
        while True:
            params = self.param_queue.get()
            response = requests.get(self.api_url, headers=self.headers, params=params).json()
            self.json_queue.put(response)
            self.param_queue.task_done()

    def parse_info(self):
        while True:
            response = self.json_queue.get()
            movie_list = response['data']['hitDocs']
            for movie in movie_list:
                item = dict()
                item['title'] = movie['title']
                item['subtitle'] = movie['subtitle']
                item['story'] = movie['story']
                self.content_queue.put(item)
            self.json_queue.task_done()

    @staticmethod
    def get_md5(value):
        md5_hash = hashlib.md5(str(value).encode('utf-8')).hexdigest()
        return md5_hash

    def save_info(self):
        while True:
            item = self.content_queue.get()
            value = self.get_md5(item)
            res = self.redis_client.sadd("movie:filter", value)
            if res:
                self.collection.insert_one(item)
                print('保存成功', item)
            else:
                print('数据重复')
            self.content_queue.task_done()

    def main(self):
        process_obj_list = list()
        p_process = Process(target=self.get_url)
        process_obj_list.append(p_process)

        for _ in range(3):
            p_get_movie = Process(target=self.get_movie_info)
            process_obj_list.append(p_get_movie)

        p_parse = Process(target=self.parse_info)
        process_obj_list.append(p_parse)

        p_save = Process(target=self.save_info)
        process_obj_list.append(p_save)
        for p in process_obj_list:
            p.daemon = True
            p.start()
            # 进程启动需要消耗大量时间
            time.sleep(0.2)

        for q in [self.param_queue, self.content_queue, self.json_queue]:
            q.join()  # 队列中如果计数器不为零 会堵塞
        print('主进程结束')


if __name__ == '__main__':
    tv = mgTV()
    tv.main()
