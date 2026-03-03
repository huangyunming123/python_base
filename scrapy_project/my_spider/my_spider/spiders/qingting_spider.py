import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse


class QingTingpider(scrapy.Spider):
    name = "qingting"  # 爬虫脚本名称
    allowed_domains = ["m.qingting.fm", "pic.qtfm.cn"]  # 爬虫运行抓取的域名 图片的域名不写会被停止

    start_urls = ["https://m.qingting.fm/rank/"]  # 当前爬虫脚本启动之后访问的地址

    # 启动框架的时候 先加载Spider类 当前类是基础自Spider  加载后会构建一个request 给引擎 然后引擎丢给队列
    def parse(self, response: HtmlResponse, **kwargs):
        # 解析数据
        a_list = response.xpath('//div[@class="rank-list"]/a')
        for a_temp in a_list:
            rank_num = a_temp.xpath("./div[@class='badge']/text()").extract_first()
            img_url = a_temp.xpath("./img[@class='cover']/@src").extract_first()
            name = a_temp.xpath('./div[@class="content"]/div[@class="title"]/text()').extract_first()
            desc = a_temp.xpath('./div[@class="content"]/div[@class="desc"]/text()').extract_first()
            data = {
                "type": "info",
                "rank_num": rank_num,
                "img_url": img_url,
                "name": name,
                "desc": desc
            }
            #      yield 可以返回 dict  item  None  request
            yield data
            # 需要再parse 函数中 重新构建一个新的request对象 并对图片地址发送请求
            # need resend an image request in parse method
            #     scrapy 如果yield 是一个字典  item 会传给pipelines  如果是request  则会传给调度器
            yield scrapy.Request(img_url, callback=self.image_parse, cb_kwargs={"image_name": name})

        pass

    # image_name 与 cb_kwargs 的key 要保持相同
    @staticmethod
    def image_parse(response: HtmlResponse, image_name):
        yield {
            "type": "image",
            "image_name": image_name + '.jpg',
            "image_content": response.body
        }


if __name__ == '__main__':
    cmdline.execute('scrapy crawl qingting'.split())
