import scrapy
from scrapy import cmdline
from HcInfoDataSpider.items import HcinfodataspiderItem

class HcinfospiderSpider(scrapy.Spider):
    name = "HcInfoSpider"
    allowed_domains = ["www.cninfo.com.cn"]

    # start_urls = ["http://www.cninfo.com.cn/new/disclosure"]
    # http: // www.cninfo.com.cn / new / commonUrl?url = disclosure / list / notice

    # http: // www.cninfo.com.cn / new / disclosure   classifiedAnnouncements

    def start_requests(self):
        url = "http://www.cninfo.com.cn/new/disclosure"
        for page in range(1, 6):
            data = {
                "column": "szse_latest",
                "pageNum": str(page),
                "pageSize": "30",
                "sortName": "",
                "sortType": "",
                "clusterFlag": "true"
            }
            yield scrapy.FormRequest(url=url, formdata=data, callback=self.parse)

    def parse(self, response):
        for info_list in response.json()['classifiedAnnouncements']:
            for info in info_list:
                item = HcinfodataspiderItem()  # 启用items文件进行数据验证
                item['announcementTitle'] = info['announcementTitle']
                item['announcementTypeName'] = info['announcementTypeName']
                item['batchNum'] = info['batchNum']
                item['secName'] = info['secName']
                item['adjunctType'] = info['adjunctType']
                yield item



if __name__ == '__main__':
    cmdline.execute('scrapy crawl HcInfoSpider'.split())
