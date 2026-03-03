import asyncio

import aiomysql


async def conn_mysql():
    async with aiomysql.connect(host='localhost', port=3306, user='root', password='wjt666666.', db='myDB') as conn:
        async with conn.cursor() as cursor:
            sql = "select * from ali_work;"
            await cursor.execute(sql)
            result = await cursor.fetchall()  # 如果不加await 返回的是一个future  所以需要加一个await  如果不是future 正常是可以不加
            print(result)


asyncio.run(conn_mysql())
