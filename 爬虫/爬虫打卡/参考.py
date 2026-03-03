import requests
from lxml import etree

url = 'https://sh.lianjia.com/ershoufang/pudong/pg2/'
header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36 Edg/118.0.2088.46'
}

resp = requests.get(url, headers=header)
etree = etree.HTML(resp.text)
data = etree.xpath('//ul[@class="sellListContent"]/li')
for i in data:
    title = i.xpath('.//div[@class="title"]/a/text()')[0]
    flood = i.xpath('.//div[@class="flood"]/div[1]/text()')[0]
    address = i.xpath('.//div[@class="address"]/div[1]/text()')[0]
    followInfo = i.xpath('.//div[@class="followInfo"]/text()')[0]
    unitPrice = i.xpath('.//div[@class="priceInfo"]/div[2]/span/text()')[0]
    priceInfo = i.xpath('.//div[@class="priceInfo"]/div[1]//text()')[1] + i.xpath('.//div[@class="priceInfo"]/div[1]//text()')[2]
    print(title, flood, address, followInfo, unitPrice, priceInfo)