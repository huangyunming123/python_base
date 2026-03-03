import requests
from lxml import etree


class DaiLi:
    def __init__(self):
        self.base_url = 'http://www.ip3366.net/?stype=1&page={}'
        self.test_url = 'http://httpbin.org/ip'
        # self.test_url = 'https://www.baidu.com'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
        }

    def get_data(self, page):
        response = requests.get(self.base_url.format(page), headers=self.headers)
        return response

    @staticmethod
    def parse_data(response):
        selector = etree.HTML(response.content)
        x_list = selector.xpath('//tbody/tr')
        ipList = list()
        for tr in x_list:
            item = dict()
            item['ip'] = tr.xpath('./td[1]/text()')[0]
            item['port'] = tr.xpath('./td[2]/text()')[0]
            ipList.append(item)
        return ipList

    def test_ip(self, ip_list):
        success_list = list()
        for ip_add in ip_list:
            proxies = {
                'http': 'http://' + ip_add['ip'] + ":" + ip_add['port']
            }
            try:
                res = requests.get(self.test_url, headers=self.headers, proxies=proxies, timeout=1)
                if res.status_code == 200:
                    print('success')
                    success_list.append(proxies)
            except Exception as e:
                print('pass')
        return success_list

    def main(self):
        for page in range(1, 3):
            response = self.get_data(page)
            ip_list = self.parse_data(response)
            success_ip = self.test_ip(ip_list)
            print(success_ip)


if __name__ == '__main__':
    daili = DaiLi()
    daili.main()
