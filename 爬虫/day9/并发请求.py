import asyncio

import aiohttp


async def baidu_spider():
    print('百度爬虫')
    url = 'https://www.baidu.com'
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            result = await response.text()
            return result


async def sougou_spider():
    print('搜狗爬虫')
    url = 'https://www.sogou.com'
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            result = await response.text()
            return result


async def jingdong_spider():
    print('搜狗爬虫')
    url = 'https://www.sogou.com'
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            result = await response.text()
            return result


def print_result(task_obj):
    print('下载内容为:', task_obj.result())


"""
task 对象在执行完毕后可以使用 add_done_callback 方法调用指定的其他普通函数
"""
async def main():
    task_baidu = asyncio.create_task(baidu_spider())
    task_baidu.add_done_callback(print_result)

    jing_dong = asyncio.create_task(jingdong_spider())
    jing_dong.add_done_callback(print_result)

    so_gou = asyncio.create_task(sougou_spider())
    so_gou.add_done_callback(print_result)
    await asyncio.wait([task_baidu, jing_dong, so_gou])


if __name__ == '__main__':
    asyncio.run(main())
