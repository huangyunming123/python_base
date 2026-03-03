import hashlib

import pymongo
import redis
import requests


class SearchMGTV:
    url = 'https://pianku.api.mgtv.com/rider/list/pcweb/v3'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
    }

    def __init__(self):
        self.mongo_client = pymongo.MongoClient()
        self.collection = self.mongo_client['movie']['info2']
        self.redis_client = redis.Redis(host="localhost", port=6379, db=0,password='wjt666666.')

    @classmethod
    def get_movie_info(cls, params):
        response = requests.get(cls.url, headers=cls.headers, params=params).json()
        return response

    def parse_data(self, response):
        movie_list = response['data']['hitDocs']
        for item in movie_list:
            dict_data = dict()
            dict_data['title'] = item['title']
            dict_data['story'] = item['story']
            dict_data['subtitle'] = item['subtitle']
            self.save_data(dict_data)

    @staticmethod
    def getMd5(value):
        # 将字典转字符串 再转字节进行md5编码
        md5_hash = hashlib.md5(str(value).encode('utf-8'))
        # hash 结果是32位
        hexdigest = md5_hash.hexdigest()
        return hexdigest

    def save_data(self, item):
        md_5 = self.getMd5(item)
        # 保持成功返回1  失败返回0
        sadd = self.redis_client.sadd('movie:filter', md_5)
        if sadd:
            self.collection.insert_one(item)
            print('保存成功')
        else:
            print('数据重复')

    def main(self):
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
            info = self.get_movie_info(params)
            self.parse_data(info)


if __name__ == '__main__':
    mgtv = SearchMGTV()
    mgtv.main()
