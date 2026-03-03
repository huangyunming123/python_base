# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import os

import pymongo


class MySpiderPipeline:
    # 开启爬虫时执行，只执行一次
    def open_spider(self, spider):
        if spider.name == 'douban_spider':
            self.mongo_client = pymongo.MongoClient()
            self.connection = self.mongo_client['py_spider']['doubanTop250']

    def process_item(self, item, spider):
        if spider.name == 'douban_spider':
            type = item.get('type')
            if type == 'info':
                client = pymongo.MongoClient()
                connection = client['py_spider']['doubanTop250']
                connection.insert_one(item)
                print('插入成功！')
            elif type == 'image':
                down_load_path = os.getcwd() + '/download/'
                if not os.path.exists(down_load_path):
                    os.mkdir(down_load_path)
                img_name = item.get("image_name")
                with open(down_load_path + img_name, 'wb') as f:
                    f.write(item.get('image_content'))
                    print('图片下载成功')
            else:
                print('类型不符合规定', type)

    # 关闭爬虫时执行，只执行一次。
    # 如果爬虫中间发生异常导致崩溃，close_spider可能也不会执行
    def close_spider(self, spider):
        if spider.name == 'douban_spider':
            self.mongo_client.close()
