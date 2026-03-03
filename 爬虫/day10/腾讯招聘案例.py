import time
from multiprocessing.context import Process

from multiprocessing import JoinableQueue
from queue import Queue
'''
进程与进程 数据不共享 所以进程1 得到的数据需要通过一个共工空间来共享给进程2
# JoinableQueue 是 Queue 的子类    Queue 是进程不安全  Joinxxx 是进程安全 


一般用计数器 做 死循环的结束条件（while True 从队列里取值）
'''

import jsonpath
import pymongo
import requests

url = 'https://careers.tencent.com/tencentcareer/api/post/Query?timestamp=1701229274549&countryId=&cityId=&bgIds=&productId=&categoryId=&parentCategoryId=&attrId=&keyword=Senior&pageIndex=1&pageSize=10&language=zh-cn&area=cn'

headers = {
    "User-Agent": 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                  'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
}


def get_work_info_json(page_num, queue):
    params = {
        "timestamp": "1701229274549",
        "countryId": "",
        "cityId": "",
        "bgIds": "",
        "productId": "",
        "categoryId": "",
        "parentCategoryId": "",
        "attrId": "",
        "keyword": "Senior",
        "pageIndex": page_num,
        "pageSize": "10",
        "language": "zh-cn",
        "area": "cn"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        res = response.json()
        json = dict()
        json['id'] = jsonpath.jsonpath(res, '$..Id')[0]
        json['CountryName'] = jsonpath.jsonpath(res, '$..CountryName')[0]
        json['CategoryName'] = jsonpath.jsonpath(res, '$..CategoryName')[0]
        json['RecruitPostName'] = jsonpath.jsonpath(res, '$..RecruitPostName')[0]
        json['PostId'] = jsonpath.jsonpath(res, '$..PostId')[0]
        json['RecruitPostId'] = jsonpath.jsonpath(res, '$..RecruitPostId')[0]
        print(json)
        queue.put(json)


def save_info(queue):
    client = pymongo.MongoClient()
    collection = client['py_spider']['tx_work']
    while True:
        dict_data = queue.get()
        collection.insert_one(dict_data)
        # 将队列中的计数器减一  如果计数器为0  则可以直接退出程序
        queue.task_done()


if __name__ == '__main__':
    queue = JoinableQueue()
    l_process = list()

    for page in range(10):
        process = Process(target=get_work_info_json, args=(page, queue))
        l_process.append(process)

    p = Process(target=save_info, args=(queue,))
    l_process.append(p)

    for pro_obj in l_process:
        pro_obj.daemon = True
        pro_obj.start()

    time.sleep(2)
    print('阻塞中')
    queue.join() # 队列中如果计数器不为零 会堵塞
    print('主程序退出')


