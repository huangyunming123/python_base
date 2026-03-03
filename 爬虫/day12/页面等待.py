'''
页面等待
某些网站 一些控件加载慢 导致报错

'''
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)
# 等待10s 如果还没加载完就报错   获取控件得用这个方法 不能直接 browser.find  容易报错
wait_obj = WebDriverWait(browser, 10)
browser.get('https://www.jd.com')
# 如果加载成功 则返回对象  如果没加载成功 则报错
result = wait_obj.until(expected_conditions.presence_of_element_located((By.ID, 'key')))

element = browser.find_element(By.TAG_NAME, "button")
print(result)
result.send_keys("test")
element.click()
time.sleep(2)