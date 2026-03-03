"""
分析思路:
    首页中获取汽车id
    将获取到的汽车id 拼接到列表
    保存数据

1、协程不稳定 过度依赖解释器版本
2、轻轻过快 耗ip 容易被封


"""
import hashlib

from lxml import etree

import asyncio

import aiohttp
import aiomysql
import redis
from pip._vendor import chardet


class CarSpider:
    redis_client = redis.Redis(host="localhost", port=6379, db=0, password='wjt666666.')

    def __init__(self):
        self.index_url = 'https://www.che168.com/chengdu/a0_0msdgscncgpi1ltocsp{}exx0/?pvareaid=102179#currengpostion'
        self.api_url = 'https://cacheapigo.che168.com/CarProduct/GetParam.ashx?specid={}'
        self.headers = {
            "User-Agent": 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
        }

    async def get_card_id(self, page, session, pool):
        async with session.get(self.index_url.format(page)) as response:
            content = await response.read()
            encoding = chardet.detect(content)['encoding']
            # 汽车之家会检查频繁请求 如果频繁请求 则将页面替换成UTF-8 格式 且无法获取页面中的 汽车id
            res = ''
            if encoding == 'GB2312' or encoding == 'ISO-8859-1':
                res = content.decode('gbk')
                print('通过了')
                # print(res)
            else:
                res = content.decode(encoding)
                print("被反爬虫了")
            html = etree.HTML(res)
            id_list = html.xpath("//div[@class='tp-cards-tofu fn-clear']/ul/li/@specid")
            print(id_list)
            if id_list:
                tasks = [asyncio.create_task(self.get_car_info(spec_id, session, pool)) for spec_id in id_list]
                await asyncio.wait(tasks)

    async def get_car_info(self, spec_id, session, pool):
        async with session.get(self.api_url.format(spec_id), headers=self.headers) as response:
            result = await response.json()
            # 用get 来取可以判空 直接[]取会报错get_card_id
            try:
                if result['returncode'] == 0 and (not result['result'] == None) and (
                        len(result['result']['paramtypeitems']) > 0):
                    item = dict()
                    item['c_name'] = result['result']['paramtypeitems'][0]['paramitems'][0]['value']
                    item['price'] = result['result']['paramtypeitems'][0]['paramitems'][1]['value']
                    item['brand'] = result['result']['paramtypeitems'][0]['paramitems'][2]['value']
                    item['altitude'] = result['result']['paramtypeitems'][1]['paramitems'][0]['value']
                    item['breadth'] = result['result']['paramtypeitems'][1]['paramitems'][1]['value']
                    item['c_length'] = result['result']['paramtypeitems'][1]['paramitems'][2]['value']
                    await asyncio.create_task(self.save_car_info(item, pool))
                    # tasks.append(asyncio.create_task(self.save_car_info(item, pool)))
                else:
                    print('数据不存在')
            except Exception as e:
                print(e)

    @staticmethod
    def get_md5(dict_item):
        md5 = hashlib.md5(str(dict_item).encode('utf-8'))
        return md5.hexdigest()

    async def save_car_info(self, item, pool):
        # 使用异步上下文管理器 创建连接对象以及游标对象
        async with pool.acquire() as conn:
            async with conn.cursor() as cursor:
                value = self.get_md5(item)
                # redis 支持异步 所以不需要aioredis 保存成功返回1  保存失败返回0
                res = self.redis_client.sadd('car:filter', value)
                if res:
                    sql = """insert into car_info(id,c_name,price,brand,altitude,breadth,c_length) values (%s,%s,%s,%s,%s,%s,%s);"""
                    try:
                        await cursor.execute(sql, (
                            0, item['c_name'], item['price'], item['brand'], item['altitude'],
                            item['breadth'], item['c_length']))
                        await conn.commit()
                    except Exception as e:
                        print('数据回滚->', e)
                        self.redis_client.srem('car', 'filter')
                        await conn.rollback()
                else:
                    print('数据重复')

    async def main(self):
        # 创建连接池对象
        async with aiomysql.create_pool(user='root', password='wjt666666.', db='myDB') as pool:
            # acquire() 返回链接对象
            async with pool.acquire() as conn:
                # 获取游标对象
                async with conn.cursor() as cursor:
                    create_table_sql = """
                    create table car_info(
                    id int primary key auto_increment,
                    c_name varchar(1000),
                    price varchar(199),
                    brand varchar(100),
                    altitude varchar(100),
                    breadth varchar(100),
                    c_length varchar(100)
                    )
                    """
                    # 异步代码中 必须要先检查表是否存在  直接使用if not 语句无效
                    check_table_query = "show tables like 'car_info'"
                    res = await cursor.execute(check_table_query)
                    if not res:
                        await cursor.execute(create_table_sql)
                    # 创建请求对象
            async with aiohttp.ClientSession() as session:
                tasks = [asyncio.create_task(self.get_card_id(page, session, pool)) for page in range(1, 16)]
                await asyncio.wait(tasks)


if __name__ == '__main__':
    spider = CarSpider()
    asyncio.run(spider.main())
