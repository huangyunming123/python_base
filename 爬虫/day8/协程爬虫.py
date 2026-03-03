import asyncio
import hashlib
from functools import partial

import pymongo
import redis
import requests
from bs4 import BeautifulSoup

url = 'https://movie.douban.com/top250?start=25&filter='
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                  'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
}
loop = asyncio.get_event_loop()


async def get_movie_info(page):
    # 创建一个线程池 把 requests.get 方法引用传过去 partial可以讲方法变成属性传过去
    # requests.get(url.format(page),headers=headers)
    response = await loop.run_in_executor(None, partial(requests.get, url.format(page * 25), headers=headers))
    soup = BeautifulSoup(response.text, 'lxml')
    # print(soup.prettify())
    find_all = soup.find_all('div', class_='hd')
    for title in find_all:
        print(title)

if __name__ == '__main__':
    tasks = [loop.create_task(get_movie_info(page)) for page in range(10)]
    loop.run_until_complete(asyncio.wait(tasks))
