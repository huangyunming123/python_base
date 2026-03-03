import base64
import uuid

import scrapy
from scrapy import cmdline

# ROBOTSTXT_OBEY = False  需要在setting修改 不遵守他的协议  不然scrapy 不能访问
# DEFAULT_REQUEST_HEADERS 请求头设置
from scrapy.http import HtmlResponse
from scrapy_redis.spiders import RedisSpider


class DoubanSpider(RedisSpider):
    name = "douban"
    allowed_domains = ["movie.douban.com", "img3.doubanio.com"]
    # start_urls = ["https://movie.douban.com/top250"]
    redis_key = 'top250:key'

    def parse(self, response: HtmlResponse, **kwargs):
        li_list = response.xpath("//ol[@class='grid_view']/li")
        for item in li_list:
            img = item.xpath(".//img/@src").extract_first()
            title = item.xpath(".//span[@class='title'][1]/text()").extract_first()
            rating_num = item.xpath(".//span[@class='rating_num']/text()").extract_first()
            people_num = item.xpath(".//div[@class='info']//div[@class='star']/span[4]/text()").extract_first()
            data = {
                "img": img,
                "title": title,
                "rating_num": rating_num,
                "people_num": people_num,
                "type": "info"
            }
            yield data

            yield scrapy.Request(img, callback=self.image_parse, cb_kwargs={"image_name": title})

            # 翻页代码
            if response.xpath("//span[@class='next']/a/@href"):
                next_url = response.urljoin(response.xpath("//span[@class='next']/a/@href").extract_first())
                print('开始抓取下一页', next_url)
                yield scrapy.Request(next_url, callback=self.parse)
            else:
                print('全站抓取成功')


    def image_parse(self,response: HtmlResponse, image_name):
        encode = base64.b16encode(response.body)
        img_str = encode.decode()
        yield {
            'type': 'img',
            'content': img_str,
            'img_name': image_name + '.jpg'
        }


# if __name__ == '__main__':
#     # print('scrapy crawl qingting'.split())
#     cmdline.execute('scrapy crawl douban'.split())
