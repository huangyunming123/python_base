from concurrent.futures.thread import ThreadPoolExecutor

import pymysql
import requests


class BaiduWork:
    def __init__(self):
        self.db = pymysql.connect(host="localhost", user='root', password='wjt666666.', db='myDB')
        self.cursor = self.db.cursor()
        self.api_url = 'https://talent.baidu.com/httservice/getPostListNew'
        self.headers = {
            'User-Agent': "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            'Cookie': "BIDUPSID=CF6508A27696BA1CF84F9D9B2399BC65; PSTM=1686218189; BDUSS=VRMeXQ2OHIwLXpxTGJ1b3N3UDl4MFJYbHFwfkktS0h-Z1gyam1iVEUyRHpXUXBsRVFBQUFBJCQAAAAAAAAAAAEAAADcKP7Osbu~08yrstIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAPPM4mTzzOJkL; BDUSS_BFESS=VRMeXQ2OHIwLXpxTGJ1b3N3UDl4MFJYbHFwfkktS0h-Z1gyam1iVEUyRHpXUXBsRVFBQUFBJCQAAAAAAAAAAAEAAADcKP7Osbu~08yrstIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAPPM4mTzzOJkL; BAIDUID=08FD1621D7B496A842704FF348D9D0B3:FG=1; newlogin=1; H_WISE_SIDS=110085_275733_259642_281810_281865_281887_280650_282195_278414_282058_283169_281994_283635_281050_283723_283766_283894_283981_284024_278388_284285_284277_269893_284785_284828_284879_284882_284891_282486_281696; H_WISE_SIDS_BFESS=110085_275733_259642_281810_281865_281887_280650_282195_278414_282058_283169_281994_283635_281050_283723_283766_283894_283981_284024_278388_284285_284277_269893_284785_284828_284879_284882_284891_282486_281696; MCITY=-131%3A; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; BA_HECTOR=a1ak04050004akal8401852n1imr6jm1r; BAIDUID_BFESS=08FD1621D7B496A842704FF348D9D0B3:FG=1; BCLID_BFESS=11288258818148441863; BDSFRCVID_BFESS=Bi-OJeCin6eyCgoqHfaehyJWJeKKcK3TH6eC_yV9GfpHnb-kLrd_EG0PcU8g0KuMGbYzogKK0mOTHUkF_2uxOjjg8UtVJeC6EG0Ptf8g0x5; H_BDCLCKID_SF_BFESS=tb-qVCt2fC03J4DkMRC-e55bqxby26nm3jT9aJ5nJD_bsfQmh6JabjkfLU78BqbZ2JRvobQ4QpP-HJ7jbfRIQRF0-H3mJJvTbNkJKl0MLIJYbb0xyUjYDhLWbMnMBMPjamOnaU5o3fAKftnOM46JehL3346-35543bRTLnLy5KJtMDFme5-KjTJBjaRK5b30bD5JX6rSbRjbeJTnh-nhbKCShUFs3tFLB2Q-5bT8JJ5BEn3vKf7t-tLJ2t6UBtQiWK7ioMbdJJ5T_PTKefJtKMkH-mcWWnjbX2TxoUJJQCnJhhvGXfJDWJIebPRiJPr9QgbPBhQ7tt5W8ncFbT7l5hKpbt-q0x-jLTnhVn0MMIK0HPonHj_WDjb-3f; ZFY=Scl0DR7SuU32vx8KHRfDBgvOeXr5ZuJAKhN2I9oyrP0:C; delPer=0; PSINO=2; H_PS_PSSID=39678_39713_39780_39703_39794_39688_39661_39818_39841_39898_39905; Hm_lvt_50e85ccdd6c1e538eb1290bc92327926=1699257931,1701737646; Hm_lpvt_50e85ccdd6c1e538eb1290bc92327926=1701738091;",
            'Referer': 'https://talent.baidu.com/jobs/social-list?search=s'
        }
    def __del__(self):
        self.cursor.close()
        self.db.close()

    def get_work_info(self,page):
        post_data = {
            "recruitType": "SOCIAL",
            "pageSize": 10,
            "keyWord": "java",
            "curPage": page,
            "projectType": ""
        }
        # 表单用data= json用json=
        response = requests.post(self.api_url, headers=self.headers, data=post_data)
        return response

    def parse_work_info(self, response):
        work_list = response.json()['data']['list']
        for work_info in work_list:
            education = work_info['education'] if work_info['education'] else '空'
            name = work_info['name']
            service_condition = work_info['serviceCondition']
            self.save_work_info(education, name, service_condition)

    def create_table(self):
        sql = '''
        create table if not exists baidu_work_pool(
        id int primary key auto_increment,
        education varchar(200),
        name varchar (100),
        service_condition text
        )
        '''
        try:
            self.cursor.execute(sql)
            print('创建表成功')
        except Exception as e:
            print('创建失败', e)

    def save_work_info(self, edu, name, service_condition):
        try:
            sql = '''
            insert into baidu_work_pool(id,education, name,service_condition) values(
            %s,%s,%s,%s)
            '''
            self.cursor.execute(sql, (0, edu, name, service_condition))
            self.db.commit()
            print('保存成功')
        except Exception as e:
            print('保存失败，回滚',e)
            self.db.rollback()

    def main(self):
        self.create_table()
        with ThreadPoolExecutor(max_workers=5) as pool:
            future_list = list()
            for page in range(1, 6):
                response = pool.submit(self.get_work_info, page)
                future_list.append(response)

            for item in future_list:
                self.parse_work_info(item.result())


if __name__ == '__main__':
    work = BaiduWork()
    work.main()
