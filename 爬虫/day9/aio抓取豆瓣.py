import asyncio

import aiohttp
from bs4 import BeautifulSoup

url = 'https://movie.douban.com/top250'
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                  'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
}


async def get_movie_info():
    # 用2个上下文管理器 管理请求对象跟返回对象
    # aiohttp 请求对象 与响应对象都是通过 上下文管理器创建
    # async with等同于 await 所以他俩的关系是同步的 请求对象创建成功才会去创建返回对象
    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as response:
            # text() 是耗时任务 字节转字符串
            soup = BeautifulSoup(await response.text(), 'lxml')
            div_list = soup.find_all('div', class_='hd')
            for title in div_list:
                print(title.get_text())


## 高版本另一种写法
async def main():
    tasks = [asyncio.create_task(get_movie_info()) for page in range(1)]
    await asyncio.wait(tasks)


if __name__ == '__main__':
    # loop = asyncio.get_event_loop()
    # task = [loop.create_task(get_movie_info())]
    # loop.run_until_complete(asyncio.wait(task))

    # 如果就一个可以直接写
    # asyncio.run(get_movie_info())

    # 如果是多个任务需要配合一个main 方法
    asyncio.run(main())
'''
上下文管理器是用来开启与关闭对象的
io对象：文件读写对象 、w网络请求对象 、文件读写对象
    使用io对象之后需要释放 提高系统性能


'''
