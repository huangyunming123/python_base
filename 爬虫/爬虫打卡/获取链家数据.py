import requests
from lxml import etree

url = 'https://sh.lianjia.com/ershoufang/pudong/pg%d'

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
}


def getData(url_page):
    response = requests.get(url_page, headers=headers)
    data = list()
    if (response.status_code == 200):
        try:
            selector = etree.HTML(response.content)
            title_list = selector.xpath("//ul[@class='sellListContent']/li//div[@class='title']/a")
            position_list = selector.xpath("//ul[@class='sellListContent']/li//div[@class='positionInfo']/a")
            address_list = selector.xpath("//ul[@class='sellListContent']/li//div[@class='houseInfo']/text()")
            follow_list = selector.xpath("//ul[@class='sellListContent']/li//div[@class='followInfo']/text()")
            for index in range(0, len(title_list)):
                json = dict()
                json['title'] = title_list[index].text
                json['position'] = position_list[index * 2].text + "- " + position_list[index * 2 + 1].text
                json['layout'] = address_list[index].split('|')[0]
                json['focus'] = follow_list[index].split('/')[0]
                data.append(json)
            print(data)
        except Exception as e:
            print(f'请求{url_page}异常,except = {e}')


if __name__ == '__main__':
    for i in range(0, 10):
        if 0 == i:
            getData("https://sh.lianjia.com/ershoufang/pudong/")
        else:
            getData(url % i)
