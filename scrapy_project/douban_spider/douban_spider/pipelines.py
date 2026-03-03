# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import os

import pymongo
from itemadapter import ItemAdapter


class DoubanSpiderPipeline:
    def process_item(self, item, spider):
        type = item.get('type')
        if type == 'info':
            client = pymongo.MongoClient()
            connection = client['py_spider']['doubanTop250']
            connection.insert_one(item)
        elif type == 'img':
            down_load_path = os.getcwd() + '/download/'
            if not os.path.exists(down_load_path):
                os.mkdir(down_load_path)
            img_name = item.get("img_name")
            with open(down_load_path + img_name, 'wb') as f:
                f.write(item.get('content'))
                print('图片下载成功')
        else:
            print('类型不符合规定',type)
