import requests
from lxml import etree
class Lianjia:
    url = "https://sh.lianjia.com/ershoufang/pudong/pg{}/"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36"
    }

    def get_data(self):
        for page in range(1,3):
            resp = requests.get(self.url.format(page), headers=self.headers)
            return resp

    def parse_data(self,resp):
        html = etree.HTML(resp.text)
        li_list = html.xpath('//ul[@class="sellListContent"]/li')
        for li in li_list:
            item = {}
            item['title'] = li.xpath(".//div[@class='title']/a")[0].text
            item['positionInfo'] = "-".join(i.text for i in li.xpath(".//div[@class='positionInfo']/a"))
            item['houseInfo'] = li.xpath('.//div[@class="address"]/div/text()')[0]
            item['followInfo'] = li.xpath('.//div[@class="followInfo"]/text()')[0]
            item['totalPrice'] = li.xpath('.//div[@class="priceInfo"]/div[@class="totalPrice totalPrice2"]/span')[0].text + "万"
            item['unitPrice'] = li.xpath('.//div[@class="priceInfo"]/div[@class="unitPrice"]/span')[0].text
            print(item)
    def main(self):
        data = self.get_data()
        self.parse_data(data)

if __name__ == '__main__':
    lianjia = Lianjia()
    lianjia.main()