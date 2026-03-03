import asyncio

from aiohttp import ClientSession

"""
aio 可以用作客户端跟服务端  写爬虫就用客户端就好

"""
url = 'https://www.baidu.com'
headers = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                  'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
}


async def get_baidu():
    # 通过上下文管理器创建请求对象
    # 数据库连接文件对象  在退出任务时会自动执行你指定的方法
    async with ClientSession() as session:
        # 这个上下文管理器是自动关闭response 对象
        async with session.get(url, headers=headers) as response:
            # 这段代码是耗时任务  content 是字节  转文本是耗时任务  requests 是text  这里是text() 是一个协程函数
            result = await response.text()
            print(result)


if __name__ == '__main__':
    asyncio.run(get_baidu())
