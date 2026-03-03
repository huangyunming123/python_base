'''

//li[1]//div[@class='hd']//a/span[1]

////div[@class='hd']//a/span[1]
'''
import json

import pymysql
import requests
from lxml import etree


def insert(list):
    print(list)
    db = pymysql.connect(host="localhost", user="root", password="wjt666666.", db="myDB")
    cursor = db.cursor()
    try:
        for data in list:
            sql = "insert into webInfo(name,org_url,rank_sort,url,type) values ('%s','%s','%s','%s','%s')" % (
                data['name'], data['orgUrl'], data['index'], data['img'],1)
            print(sql)
            cursor.execute(sql)
            db.commit()
            print("插入成功")
    except Exception as e:
        db.rollback()
        print(f"插入失败回滚，原因是{e}")
    finally:
        db.close()


if __name__ == '__main__':
    url = 'https://movie.douban.com/top250'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
        'Cookie': 'bid=bsG0UK4PVP8; _pk_id.100001.4cf6=688fa759718e9941.1697427705.; __utmc=30149280; __utmc=223695111; __utmz=223695111.1697427705.1.1.utmcsr=baidu|utmccn=(organic)|utmcmd=organic; __yadk_uid=En5RZ8ipoA5wLgRU2FuFYv0xDVJHPDLe; ll="108288"; __utmz=30149280.1697534956.2.2.utmcsr=baidu|utmccn=(organic)|utmcmd=organic; ap_v=0,6.0; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1698223501%2C%22https%3A%2F%2Fwww.baidu.com%2Flink%3Furl%3DXQkqEFaEMeSJYb_dvf77JG94EXvQdkrCHMo3smbvwwCbFV42yyUnzHxiNcPhrnJt1KdDFVgNts29uDXK96iy-07g8wYO1aBHFMHg-Fubh1rjCIqylZXVqjhjZonPiDPT%26wd%3D%26eqid%3Dfd80564000019e6c00000002652cb0f0%22%5D; _pk_ses.100001.4cf6=1; __utma=30149280.375235218.1697427705.1697534956.1698223501.3; __utmb=30149280.0.10.1698223501; __utma=223695111.1497307990.1697427705.1697427705.1698223501.2; __utmb=223695111.0.10.1698223501; _vwo_uuid_v2=D0148C7316E56BAE1462A421A4819EA91|69b45570837e162abb74104d865adeb3'
    }
    res = requests.get(url, headers=headers)
    selector = etree.HTML(res.content)
    name_list = selector.xpath("//div[@class='hd']/a/span[1]/text()")
    rank_list = selector.xpath("//div[@class='pic']/em/text()")
    url_list = selector.xpath("//div[@class='pic']/a/@href")
    img_list = selector.xpath("//div[@class='pic']/a/img/@src")
    list = []
    for index in range(1, len(rank_list)):
        dict = {}
        dict['index'] = rank_list[index]
        dict['name'] = name_list[index]
        dict['orgUrl'] = url_list[index]
        dict['img'] = img_list[index]
        # json_data = json.dumps(dict)
        list.append(dict)
    # for i in list:
    #     print(i)
    insert(list)
