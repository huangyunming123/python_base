# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import pymongo
from itemadapter import ItemAdapter


class HcinfodataspiderPipeline:
    def process_item(self, item, spider):
        return item

class MongoPipeline:

    def process_item(self, item, spider):
        if spider.name == 'HcInfoSpider':
            connect = self.mongoClient['py_spider']['scrapy_hc_work']
            connect.insert_one(dict(item))
            print('插入成功')

        # 爬虫开启前运行一次

    def open_spider(self, spider):
        if spider.name == 'HcInfoSpider':
            self.mongoClient = pymongo.MongoClient()

        # 爬虫关闭时运行一次

    def close_spider(self, spider):
        if spider.name == 'HcInfoSpider':
            self.mongoClient.close()