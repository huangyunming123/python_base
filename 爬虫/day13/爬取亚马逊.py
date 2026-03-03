from queue import Queue

import pymysql
# 下载当前框架需要确保当前环境是一个新的虚拟环境  不然会跟别的框架包冲突
import requests
import retrying as retrying
from feapder.network.user_agent import get
from loguru import logger
from lxml import etree


'''
https://www.amazon.com/s?rh=n%3A21521540&fs=true&ref=lp_2152158051_sar

'''


class Amazon:
    proxy = {
        'http': 'http://202.103.150.70:17251',
        'https': 'http://202.103.150.70:17251'
    }
    def __init__(self):
        self.url = 'https://www.amazon.cn/nav/ajax/hamburgerMainContent?ajaxTemplate=hamburgerMainContent&pageType=Gateway&hmDataAjaxHint=1&navDeviceType=desktop&isSmile=0&isPrime=0&isBackup=false&hashCustomerAndSessionId=14fdd1ce50b7e5fd6643b00c1570916e192feb79&languageCode=zh_CN&environmentVFI=AmazonNavigationCards%2Fdevelopment-nov13patch%40B6165608796-AL2_x86_64&secondLayerTreeName=apparel_shoes%2Bcomputer_office%2Bhome_kitchen%2Bbeauty_pca%2Bsports_outdoor%2Bgrocery%2Bbaby_toy%2Bphones_elec%2Bjewelry_watch%2Bhome_improvement%2Bvideo_game%2Bmusical_instrument%2Bcamera&customerCountryCode=null'
        self.db = pymysql.connect(host='localhost', user='root', password='wjt666666.', db='myDB')
        self.cursor = self.db.cursor()
        self.headers = {
            "Referer": "https://www.amazon.cn",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            "X-Requested-With": "XMLHttpRequest"

        }
        # self.proxy_ip = ''
        # self.ip_queue = JoinableQueue()
        # 商品分类地址
        self.classify_url_queue = Queue()
        # 商品详情地址
        self.detail_url_queue = Queue()
        # 商品数据队列
        self.shop_info_queue = Queue()

    def create_table(self):
        sql = """
        create table if not exists amazon_shop(
        id int primary key auto_increment,
        price varchar(255) not null,
        title varchar(255) not null,
        goods_url varchar(255) not null
        )
        """

        try:
            self.cursor.execute(sql)
            print('创建成功')
        except Exception as e:
            print('表创建失败', e)

    # 默认是5
    @retrying.retry(stop_max_attempt_number=3)
    def get_data(self, url):
        # 从代理池中随机获取一个
        self.headers['User-agent'] = get()
        response = requests.get(url, headers=self.headers,proxies=self.proxy)
        return response

        try:
            self.cursor.execute(sql)
            print('创建成功')
        except Exception as e:
            print('表创建失败', e)

    # 默认是5
    @retrying.retry(stop_max_attempt_number=3)
    def get_data(self, url):
        # 从代理池中随机获取一个
        self.headers['User-agent'] = get()
        response = requests.get(url, headers=self.headers)
        return response

    def get_classify_info(self):
        try:
            response = self.get_data(self.url).json()['data']
            # response = self.get_data(self.url).content.decode()
            tree = etree.HTML(response)
            li_list = tree.xpath("//ul//li[position()>2]")
            for li in li_list:
                item = dict()
                if li.xpath('./a/text()'):
                    if '全部' in li.xpath('./a/text()')[0]:
                        continue
                    if 'http' in li.xpath('./a/@href')[0]:
                        continue
                    item['title'] = li.xpath('./a/text()')[0]
                    # item['href'] = li.xpath('./a/@href')[0]
                    item['href'] = li.xpath('./a/@href')[0].split('=')[1].split('&')[0]
                    print(item)
                    self.classify_url_queue.put(item)
        except Exception as e:
            print('请求失败', e)
            logger.error(self.url)

    def get_detail_url(self):
        info_url = self.classify_url_queue.get()
        try:
            # 是静态页面
            response = self.get_data('https://www.amazon.com/s?rh=n%3A' + info_url['href'] + "&fs=true").text
            print(response)
        except Exception as e:
            print('访问失败', e)
        # self.classify_url_queue.task_done()


if __name__ == '__main__':
    amazon = Amazon()
    amazon.get_classify_info()
    amazon.get_detail_url()
