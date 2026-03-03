# 创建浏览器
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)
# browser.get('https://www.baidu.com')
# # 查询请求信息
# print(browser.get_cookie())
# # 根据xpath 来找    send_keys  是输入内容
# browser.find_element(By.ID, 'kw').send_keys("java")
# time.sleep(1)
# browser.find_element(By.ID, 'su').click()
# time.sleep(5)
browser.get("https://mail.163.com/")
elements = browser.find_element(By.XPATH, "//input[@name='email']")
print(elements)