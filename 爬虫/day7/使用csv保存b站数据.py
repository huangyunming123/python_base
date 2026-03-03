import csv

import requests


class SaveVideoInfo:
    def __init__(self):
        self.url = 'https://api.bilibili.com/x/web-interface/wbi/search/type?category_id=&search_type=video&ad_resource=5654&__refresh__=true&_extra=&context=&page={}&page_size=42&from_source=&from_spmid=333.337&platform=pc&highlight=1&single_column=0&keyword=%E7%BE%8E%E5%A5%B3&qv_id=ZbRyTI7tUBVHVu5D05Nyna378EIpSIh0&source_tag=3&gaia_vtoken=&dynamic_offset=144&web_location=1430654&w_rid=910c65f6cc01fc229a926fc9bf7cfb52&wts=1699067004'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) '
                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1',
            'Cookie': "buvid3=77A4E5F2-69E7-BB42-A010-2E45939002FF22190infoc; b_nut=1688522022; _uuid=E7A3786F-810910-5F101-B7AE-EE1048C992810522642infoc; FEED_LIVE_VERSION=V8; header_theme_version=CLOSE; home_feed_column=5; buvid4=70E95EA6-D18B-EA1F-C428-D39A3B81FE7723411-023070509-A%2BlFilB%2B3P4VoQZzqpag9g%3D%3D; CURRENT_FNVAL=4048; rpdid=|(k|kmJluu~m0J'uY)))~~mkR; DedeUserID=357978580; DedeUserID__ckMd5=dc91cd115de07805; CURRENT_QUALITY=80; enable_web_push=DISABLE; browser_resolution=1440-721; fingerprint=cab38ba69d9d2304ca91aeb0cf5fb465; buvid_fp_plain=undefined; buvid_fp=2dc4d04ae2cb531b8c52da87333278fb; innersign=0; bp_video_offset_357978580=858918967311335426; bsource_origin=bddj; bsource=bddj; PVID=3; b_lsid=6A6622AC_18B98313777; SESSDATA=b138fbbe%2C1714617445%2C4da27%2Ab2CjBYFoDYbFsw16i5p2Tb9GHbfW85Sl382gYKU-zhnG2v4Q-a0um3BX4N3dr68z6KUQoSVmdnRENrdEpfekFqcnEzd0xSbm9Ycnlqem1LQTNSVldnSkZTWFUtaXdZN2Jod3dWVEM0WXpWc3lvZF9Xb19WdE9ObE5ON0EzRkJsb2RGaE5VSUE1WDBRIIEC; bili_jct=f1689f428b73f69ee38a36b351d990e0; sid=611jb3a3; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2OTkzMjQ2NDgsImlhdCI6MTY5OTA2NTM4OCwicGx0IjotMX0.cvRavCIcekJDDb4KC2X0QIvvVdi7Z1dXixNHRRU6Vlw; bili_ticket_expires=1699324588"
        }
        # newline = '' 则换行符会直接返回 而不是全部被替代为 \n 不同系统的换行符不同

    def save(self):
        with open('video_info_.csv', 'a', encoding='utf-8', newline='') as f:
            # 定义表头
            filed_name = ['author', 'arcurl', 'tag']
            #  转字典写入
            f_csv = csv.DictWriter(f, fieldnames=filed_name)  # filename= 可不写
            print(f_csv)
            # 真正写入
            # f_csv.writeheader()
            for page in range(1, 6):
                response = requests.get(self.url.format(page), headers=self.headers).json()
                for result in response['data']['result']:
                    data = dict()
                    data['author'] = result['author']
                    data['arcurl'] = result['arcurl']
                    data['tag'] = result['tag']
                    print(data)
                    # f_csv.writerow(data)


if __name__ == '__main__':
    info = SaveVideoInfo()
    info.save()
