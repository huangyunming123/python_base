import pymongo
import requests


class MovieInfo:
    url = 'https://pcw-api.iqiyi.com/search/recommend/list?channel_id=2&data_type=1&mode=11&page_id={}&ret_num=48&session=b64d98ef0f9df51fbe2f9b8ccd834926&three_category_id=15;must'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
    }
    proxy = "socks5://16yun:16ip@www.16yun.cn:11111"
    def __init__(self):
        self.client = pymongo.MongoClient()
        self.collection = self.client['movie']['info_1']

    @classmethod
    def get_data(cls, page):
        data = requests.get(cls.url.format(page), headers=cls.headers).json()
        return data

    def parse_data(self):
        for page in range(1, 10):
            info_list = self.get_data(page)['data']['list']
            insert_data = list()
            for item in info_list:
                dict_data = dict()
                dict_data['name'] = item['name']
                dict_data['description'] = item['description']
                dict_data['playUrl'] = item['playUrl']
                insert_data.append(dict_data)
            self.collection.insert_many(insert_data)


if __name__ == '__main__':
    info = MovieInfo()
    info.parse_data()
