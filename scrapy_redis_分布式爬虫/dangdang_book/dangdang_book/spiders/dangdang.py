import scrapy
from scrapy.http import HtmlResponse
from scrapy_redis.spiders import RedisSpider
from ..items import DangdangBookItem


# 相对路径启动需要用命令

class DangdangSpider(RedisSpider):
    name = "dangdang"
    allowed_domains = ["dangdang.com"]
    # start_urls = ["https://search.dangdang.com"]

    redis_key = 'dangdang_book:key'

    def parse(self, response: HtmlResponse, **kwargs):
        li_list = response.xpath("//ul[@class='bigimg']/li")
        for li in li_list:
            item = dict()
            item['title'] = li.xpath('./a/@title').extract_first()
            item['price'] = li.xpath("./p[@class='price']/span[@class='search_now_price']/text()").extract_first()
            item['author'] = li.xpath('./p[@class="search_book_author"]/span[1]/a[1]/@title').extract_first()
            item['date_data'] = li.xpath('./p[@class="search_book_author"]/span[last()-1]/text()').extract_first()
            item['detail'] = li.xpath('./p[@class="detail"]/text()').extract_first() \
                if li.xpath\
                ('./p[@class="detail"]/text()') else '空'
            item['producer'] = li.xpath(
                './p[@class="search_book_author"]/span[last()]/a/text()').extract_first() \
                if li.xpath(
                './p[@class="search_book_author"]/span[last()]/a/text()') else '空'
            yield item

        if response.xpath("//div[@id='12810']//li[@class='next']/a/@href").extract_first() is not None:
            next_url = response.urljoin(
                response.xpath("//div[@id='12810']//li[@class='next']/a/@href").extract_first())
            yield scrapy.Request(url=next_url, callback=self.parse)
