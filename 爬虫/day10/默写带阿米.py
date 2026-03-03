import asyncio

import aiohttp
import aiomysql
from pip._vendor import chardet


class CarInfo:

    def __init__(self):
        self.index_url = 'https://www.che168.com/chengdu/a0_0msdgscncgpi1ltocsp{}exx0/?pvareaid=102179#currengpostion'
        self.api_url = 'https://cacheapi.che168.com/CarProduct/GetSpecListConfig.ashx?specid={}'
        self.headers = {
            "User-Agent": 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
        }

    async def get_info(self, page, session, pool):
        url_format = self.index_url.format(page)
        async with session.get(url_format, headers=self.headers) as response:
            read = await response.read()
            detect = chardet.detect(read)
            print(detect)

    async def main(self):
        async with aiomysql.create_pool(user='root', password='wjt666666.', db='myDB') as pool:
            async with pool.acquire() as conn:
                async with conn.cursor() as cursor:
                    create_table_sql = """
                            create table  myTest(
                            id primary key auto_increment,
                            name varchar (100),
                            describe varchar (100)
                            )
                            """
                    check_table_sql = """
                            show tables like 'myTest'
                            """
                    check = await cursor.execute(check_table_sql)
                    if not check:
                        await cursor.execute(create_table_sql)

            async with aiohttp.ClientSession() as session:
                tasks = [asyncio.create_task(self.get_info(page, session, pool)) for page in range(1, 5)]
                await asyncio.wait(tasks)


if __name__ == '__main__':
    info = CarInfo()
    asyncio.run(info.main())
