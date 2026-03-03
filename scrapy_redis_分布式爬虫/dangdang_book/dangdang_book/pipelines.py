# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import pymongo
import pymysql
from itemadapter import ItemAdapter


class DangdangBookPipeline:
    def open_spider(self, spider):
        if spider.name == "dangdang":
            self.db = pymysql.connect(host='localhost', user='root', password='wjt666666.', db='myDB')
            self.cursor = self.db.cursor()

            sql = '''
            create table if not exists book_info(
            id int primary key auto_increment,
            title varchar(255) not null,
            price varchar(255) not null,
            author varchar(255) not null,
            date_data varchar(255) not null,
            detail text,
            producer varchar(255) not null
            )
            '''
            try:
                self.cursor.execute(sql)
                print('创建表成功')
            except Exception as e:
                print("表创建失败", e)

    def process_item(self, item, spider):
        if spider.name == "dangdang":
            sql = '''
            insert into book_info values(%s,%s,%s,%s,%s,%s,%s)
            '''
            try:
                self.cursor.execute(sql, (
                    0, item['title'], item['price'], item['author'], item['date_data'], item['detail'],
                    item['producer']))
                self.db.commit()
                print('插入成功')
            except Exception as e:
                print("插入失败", e)
            return item  # 后面还有一个redis 管道 所以要将数据return出去

    def close_spider(self, spider):
        if spider.name == "dangdang":
            self.cursor.close()
            self.db.close()
