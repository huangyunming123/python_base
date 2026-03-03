# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import os

import pymongo as pymongo
from itemadapter import ItemAdapter


# 进行数据保存
class MySpiderPipeline:
    def process_item(self, item, spider):
        print("这里是pipeline")
        if item.get('type') == 'image':
            # 获取路径
            down_load_path = os.getcwd() + '/download/'
            if not os.path.exists(down_load_path):
                os.mkdir(down_load_path)
            # 图片保存
            image_name = item.get('image_name')
            image_content = item.get('image_content')
            if image_name:
                with open(down_load_path + image_name, 'wb') as f:
                    f.write(image_content)
                    print('保存成功', image_name)
        elif item.get("type") == 'info':
            mongo_client = pymongo.MongoClient()
            collection = mongo_client['py_spider']['qingtingFM']
            collection.insert_one(item)
            print('插入成功:', item.get('title'))
        else:
            print('数据类型不符合规定...')
