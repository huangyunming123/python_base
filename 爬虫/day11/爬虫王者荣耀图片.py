'''
首页中抓取 herolist.json文件 在文件中 存储了英雄的编号    https://pvp.qq.com/web201605/js/herolist.json

进入到某一个英雄详情页 通过抓包 抓取这个英雄的一个皮肤地址  https://game.gtimg.cn/images/yxzj/img201606/skin/hero-info/155/155-bigskin-3.jpg
                                                    155是英雄的编号  -3是皮肤的编号
从json中获取英雄编号  对皮肤路劲进行拼接 冰范文新的皮肤图片地址 使用异步的方式完成文件读写
'''
import asyncio
import os
from statistics import mode

import aiofile
import aiohttp


class heroSkin:
    def __init__(self):
        self.json_url = 'https://pvp.qq.com/web201605/js/herolist.json'
        self.skin_url = 'https://game.gtimg.cn/images/yxzj/img201606/skin/hero-info/{}/{}-bigskin-{}.jpg'
        self.headers = {
            "User-Agent": 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
        }

    async def main(self):
        task = list()
        async with aiohttp.ClientSession() as session:
            async with session.get(self.json_url, headers=self.headers) as response:
                result = await response.json(content_type=None)  # 不加这个会报错
                for item in result:
                    e_name = item['ename']
                    c_name = item['cname']
                    coro_obj = self.get_img_content(session, e_name, c_name)
                    task.append(asyncio.create_task(coro_obj))
                await asyncio.wait(task)

    async def get_img_content(self, session, e_name, c_name):
        for skin_id in range(1, 30):  # 假设最多30个皮肤
            async with session.get(self.skin_url.format(e_name, e_name, skin_id), headers=self.headers) as response:
                if response.status == 200:
                    content = await response.read()
                    async with aiofile.async_open(('./images/' + c_name + '-' + str(skin_id) + '.jpg'), mode='wb') as f:
                        await f.write(content)
                        print(c_name+'皮肤'+str(skin_id)+'保存成功')
                else:
                    break


if __name__ == '__main__':
    if not os.path.exists('./images'):
        os.mkdir('./images')
    skin = heroSkin()
    asyncio.run(skin.main())
