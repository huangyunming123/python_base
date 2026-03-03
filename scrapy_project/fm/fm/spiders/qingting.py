import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse


class QingTingSpider(scrapy.Spider):
    name = "qingting"
    allowed_domains = ["m.qingting.fm"]
    start_urls = ["https://m.qingting.fm/rank/"]

    # 声明了类型 方便 编码
    def parse(self, response: HtmlResponse):
        # 请求页面后的回调函数
        # print('手动打印返回对象', response)
        print('----1-----', response.url)
        print('----2-----', response.headers)
        print('----3-----', response.status)
        print('----4-----', response.body)
        print('----5-----', response.request.url)
        print('----5-----', response.request.headers)



if __name__ == '__main__':
    # print('scrapy crawl qingting'.split())
    cmdline.execute('scrapy crawl qingting'.split())
