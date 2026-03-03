import json

import requests
from lxml import etree


class SaveGameInfo:
    def __init__(self):
        self.url = 'https://www.4399.com/flash/'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
        }

    def getData(self):
        res = requests.get(self.url, headers=self.headers)
        res = res.content.decode('gb2312')
        html = etree.HTML(res)
        xpath = html.xpath("//div[@class='bre oh']//ul[@class='b-game cf']/li/a")
        l = list()
        for item in xpath:
            dict_data = dict()
            dict_data['title'] = item.xpath('./text()')[0]
            dict_data['href'] = item.xpath('./@href')[0]
            l.append(dict_data)
        with open('game_info.json', 'w', encoding='utf-8') as f:
            # list 无法写入 write() argument must be str, not list
            # f.write(json.dumps(l))
            # 配置缩进 禁止二次编码
            f.write(json.dumps(l, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    info = SaveGameInfo()
    info.getData()
