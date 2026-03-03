import time
from random import randint

from lxml import etree
from pymongo import MongoClient
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

'''
有 bug
'''

class WPHShop:
    mongo_client = MongoClient()
    collection = mongo_client['py_spider']['wp_shop']
    # 创建浏览器配置对象
    options = webdriver.ChromeOptions()
    # 禁止图片加载 提高速度
    prefs = {"profile.managed_default_content_settings.images": 2}
    options.add_experimental_option('prefs', prefs)
    # 创建浏览器对象
    service = Service('/usr/local/bin/chromedriver')
    browser = webdriver.Chrome(options=options, service=service)

    # 访问唯品会首页并等待输入框加载并输入文字
    def index_html(self):
        self.browser.get('https://www.vip.com')
        wait = WebDriverWait(self.browser, 10)
        el_input = wait.until(
            expected_conditions.presence_of_element_located((By.XPATH, '//*[@id="J-search"]/div[1]/input')))
        el_input.send_keys('电脑')
        el_button = wait.until(
            expected_conditions.presence_of_element_located((By.XPATH, '//*[@id="J-search"]/div[1]/a'))
        )
        time.sleep(2)
        el_button.click()
        #     当成功进入商品列表后 等待1~3秒 再操
        time.sleep(randint(1, 3))

    # 控制浏览器下滑
    def drop_down(self):
        for i in range(1, 13):
            print('翻页', i)
            # 用window     browser.execute_script(f'window.scrollBy(0,{num * 700})')
            jscode = f'document.documentElement.scrollTo{0, i * 1000}'
            self.browser.execute_script(jscode)
            time.sleep(randint(1, 3))

    def parse_data(self):
        self.drop_down()
        html = self.browser.page_source
        selector = etree.HTML(html)
        x_list = selector.xpath("//div[@class='g-row']//div[@class='c-goods-item J-goods-item c-goods-item--auto-width']//div[@class='c-goods-item-bottom']")
        div_list = self.browser.find_elements(
            By.XPATH,
            # '//section[@id="J_searchCatList"]//div[@class="c-goods-item J-goods-item c-goods-item--auto-width"]'
            "//div[@class='g-row']//div[@class='c-goods-item J-goods-item c-goods-item--auto-width']//div[@class='c-goods-item-bottom']"
        )

        for div in div_list:
            price = div.find_element(By.XPATH,
                                     '//div[@class="c-goods-item__sale-price J-goods-item__sale-price"]').text
            title = div.find_element(By.XPATH, '//div[@class="c-goods-item__name c-goods-item__name--two-line"]').text
            item = {
                'title': title,
                'price': price
            }
            self.save_data(item)
        self.next_page()

    def next_page(self):
        try:
            next_button = self.browser.find_element(By.XPATH, '//div[@id="J_pagingCt"]//a[@class="cat-paging-next"]')
            if next_button:
                next_button.click()
                self.parsse_data()
            else:
                self.browser.close()
        except Exception as e:
            print('最后一页:', e)
            self.browser.quit()

    def save_data(self, item):
        print('保存数据', item)
        self.collection.insert_one(item)

    def main(self):
        self.index_html()
        self.parse_data()


if __name__ == '__main__':
    wp_shop = WPHShop()
    wp_shop.main()
