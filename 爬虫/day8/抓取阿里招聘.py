import pymysql
import requests


class getHireInfo:
    url = 'https://talent.taotian.com/position/search?_csrf=55500144-3420-4da5-8207-8cd4d9b00b12'
    headers = {
        "User-Agent": 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1',
        "Cookie": "XSRF-TOKEN=55500144-3420-4da5-8207-8cd4d9b00b12; SESSION=RDRCQjU3NEIzRjhBRDFCNDk3REVDMjc3NDlENTg0Q0U=; cna=Hg8sHcgoe3cCAXHQdSI0U51L; xlly_s=1; isg=BEBANa5-MUsuIs1PPZ1pI7jeEcgSySSTODTjfLrTJtvUNeZfcNznIzvDTZ31sNxr"
    }

    def __init__(self):
        self.db = pymysql.connect(host='localhost', user='root', password="wjt666666.", db='myDB')
        self.cursor = self.db.cursor()
        self.create_table()

    @classmethod
    def get_info(cls):
        for page in range(1, 3):
            req_data = {"channel": "group_official_site",
                        "language": "zh",
                        "batchId": "",
                        "categories": "",
                        "deptCodes": [],
                        "key": "",
                        "pageIndex": page,
                        "pageSize": 10,
                        "regions": "",
                        "subCategories": ""}
            response = requests.post(cls.url, headers=cls.headers, json=req_data).json()
            yield response['content']['datas']

    def parse_info(self, response):
        # response 是生成器
        for work_info_list in response:
            for work_info in work_info_list:
                data = dict()
                # 如果work_info['categories']不为空 择取work_info['categories'][0] 否则为 空
                data['categories'] = work_info['categories'][0] if work_info['categories'] else '空'
                data['name'] = work_info['name']
                data['description'] = work_info['description']
                self.insert_info(0, data['categories'], data['name'], data['description'])

    def create_table(self):
        sql = '''
            create table if not exists ali_work(
            id int primary key auto_increment,
            categories varchar(200),
            work_name varchar (200),
            work_desc text)
        '''
        try:
            self.cursor.execute(sql)
            print('创建成功')
        except Exception as e:
            print(e)

    def insert_info(self, *args):
        sql = '''
        insert into ali_work(id,categories,work_name,work_desc)
        values (%s,%s,%s,%s)
        '''
        try:
            self.cursor.execute(sql, args)
            self.db.commit()
            print('插入成功')
        except Exception as e:
            print(e)
            print('插入失败', e)
            self.db.rollback()


if __name__ == '__main__':
    info = getHireInfo()
    info.parse_info(info.get_info())
