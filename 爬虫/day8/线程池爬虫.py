from concurrent.futures.thread import ThreadPoolExecutor

# def get_url(url):
#     return '返回值' + url
#
# if __name__ == '__main__':
#     base_url = 'https://jobs.51job.com/pachongkaifa/p{}/'
#     # pool = ThreadPoolExecutor(max_workers=5)
#     # 上下文管理器创建 会自动关闭
#     with ThreadPoolExecutor(max_workers=5) as pool:
#         for page in range(1, 16):
#             future = pool.submit(get_url, url=base_url.format(page))
#             print(future.result())
import pymysql
import requests


class BaiduInfo:
    url = 'https://talent.baidu.com/httservice/getPostListNew'
    headers = {
        'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1',
        # 如果请求当前的api 链接 不是从防盗链定义的url 过来的将不被放行
        "Referer": "https://talent.baidu.com/jobs/social-list?search=python"
    }

    def __init__(self):
        self.db = pymysql.connect(host='localhost', port=3306, user='root', password='wjt666666.', db='myDB')
        self.cursor = self.db.cursor()

    def get_work(self, page):
        post_data = {
            "recruitType": "SOCIAL",
            "pageSize": 10,
            "keyWord": "python",
            "curPage": page,
            "projectType": ""
        }
        response = requests.post(self.url, headers=self.headers, data=post_data).json()
        return response

    def parse_work(self, response):
        work_list = response['data']['list']
        for work in work_list:
            name_ = work['name']
            type_ = work['postType']
            condition_ = work['serviceCondition']
            self.save_data(name_, type_, condition_)

    def create_table(self):
        sql = """
                create table if not exists bd_work(
                id int primary key auto_increment,
                work_name varchar(200) not null,
                work_type varchar(200) not null,
                service_condition text)
        """
        try:
            self.cursor.execute(sql)
            print('插入成功')
        except Exception as e:
            print("创建失败", e)

    def save_data(self, work_name, work_type, service_condition):
        sql = """
        insert into bd_work(id,work_name,work_type,service_condition)values(%s,%s,%s,%s)
        """
        try:
            self.cursor.execute(sql, (0, work_name, work_type, service_condition))
            self.db.commit()
            print('插入成功')
        except Exception as e:
            print(e)
            self.db.rollback()

    def main(self):
        self.create_table()
        with ThreadPoolExecutor(max_workers=5) as pool:
            for page in range(1, 33):
                response = pool.submit(self.get_work, page)
                self.parse_work(response.result())
        self.db.close()


if __name__ == '__main__':
    info = BaiduInfo()
    info.main()
