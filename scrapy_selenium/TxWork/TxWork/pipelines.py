# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import hashlib
import json

import pymongo
import redis
from itemadapter import ItemAdapter
from scrapy.exceptions import DropItem


class TxWorkCheckPipeline:
    def open_spider(self, spider):
        if spider.name == 'tx_work_info':
            self.redisClient = redis.Redis()

    def process_item(self, item, spider):
        if spider.name == 'tx_work_info':
            item_str = json.dumps(item)
            md_hash = hashlib.md5()
            # 当前字段更新到md5
            # mac、linux默认编码是utf-8
            md_hash.update(item_str.encode('utf-8'))
            hash_value = md_hash.hexdigest()

            if self.redisClient.get(f'tx_work_item_filter:{hash_value}'):
                raise DropItem('数据重复')
            else:
                self.redisClient.set(f'tx_work_item_filter:{hash_value}',item_str)
            return item

    def close_spider(self, spider):
        if spider.name == 'tx_work_info':
            self.redisClient.close()

class TxWorkMongoPipeline:
    def process_item(self, item, spider):
        if spider.name == 'tx_work_info':
            connect = self.mongoClient['py_spider']['scrapy_tx_work']
            connect.insert_one(item)
            print('插入成功')

    # 爬虫开启前运行一次
    def open_spider(self, spider):
        if spider.name == 'tx_work_info':
            self.mongoClient = pymongo.MongoClient()

    # 爬虫关闭时运行一次
    def close_spider(self, spider):
        if spider.name == 'tx_work_info':
            self.mongoClient.close()


class TxWorkTextPipeline:
    def process_item(self, item, spider):
        if spider.name == 'tx_work_info':
            # 配置缩进 禁止二次编码
            self.file_obj.write(json.dumps(item, ensure_ascii=False, indent=4) + '\n')
            return item  # 将item 传给下面的mongoPipeLine

    # 爬虫开启前运行一次
    def open_spider(self, spider):
        if spider.name == 'tx_work_info':
            # 因为只运行一次 所以如果写在这儿的话 就不能用with open
            self.file_obj = open('tx_json_data.txt', 'a', encoding='utf-8')

    # 爬虫关闭时运行一次
    def close_spider(self, spider):
        if spider.name == 'tx_work_info':
            self.file_obj.close()
