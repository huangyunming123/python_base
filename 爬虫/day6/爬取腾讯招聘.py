# timestamp=1698905431879&countryId=&cityId=&bgIds=&productId=&categoryId=&parentCategoryId=&attrId=&keyword=python&pageIndex=2&pageSize=10&language=zh-cn&area=cn
import pymysql
import requests


class TxWork:
    url = 'https://careers.tencent.com/tencentcareer/api/post/Query?' \
          'timestamp=1698905431879&countryId=&cityId=&bgIds=&productId=&categoryId=&parentCategoryId=&attrId=' \
          '&keyword=python&pageIndex={}&pageSize=10&language=zh-cn&area=cn'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
    }

    def __init__(self):
        self.db = pymysql.connect(host='localhost', port=3306, user='root', password='wjt666666.', db='myDB')
        self.cursor = self.db.cursor()

    # 因为不需要获取init 中的属性 所以可以定义为classmethod
    # 生成器 可以进行遍历返回值 的时候获取数据 因为迭代的时候会执行 next()
    @classmethod
    def get_work_info(cls):
        for page in range(1, 3):
            response = requests.get(cls.url.format(page), headers=cls.headers).json()
            print(f'正在抓取第{page}页数据')
            work_list = response['Data']['Posts']
            yield work_list

    def create_table(self):
        sql = '''create table if not exists tx_work(
        id int primary key auto_increment,
        work_name varchar(100) not null,
        country_name varchar(100),
        city_name varchar(100),
        work_desc text
        )'''
        try:
            self.cursor.execute(sql)
            print('创建表成功')
        except Exception as e:
            print('创建失败', e)

    def insert_work_info(self, id, work_name, country_name, city_name, work_desc):
        sql = """insert into tx_work(id,work_name,country_name,city_name,work_desc)values(%s,%s,%s,%s,%s)"""
        try:
            self.cursor.execute(sql, (id, work_name, country_name, city_name, work_desc))
            self.db.commit()
        except Exception as e:
            print(e)

    def main(self):
        self.create_table()
        all_work = self.get_work_info()
        work_id = 0
        for work_list in all_work:
            for item in work_list:
                work_name = item['RecruitPostName']
                country_name = item['CountryName']
                city_name = item['LocationName']
                work_desc = item['Responsibility']
                self.insert_work_info(work_id, work_name, country_name, city_name, work_desc)
        self.db.close()


if __name__ == '__main__':
    work = TxWork()
    work.main()
