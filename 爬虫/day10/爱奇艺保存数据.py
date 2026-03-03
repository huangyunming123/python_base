from queue import Queue

import pymongo


class AIQIYI:
    def __init__(self):
        self.url = "https://pcw-api.iqiyi.com/search/recommend/list"
        self.headers = {
            "User-Agent": 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
        }
        self.queue = Queue()
        self.mongo_client = pymongo.MongoClient()
        self.collection = self.mongo_client['py_spider']['Thread_AiQiYi']

