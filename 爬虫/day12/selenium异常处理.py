import time

from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.chrome.service import Service
#
from selenium.webdriver.common.by import By

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)
# driver.get('https://www.baidu.com')

try:
    browser.get('https://www.google.com')
    time.sleep(10)
except Exception as e:
    print('发生异常=', e)
    print('超时')

try:
    browser.find_element(By.ID, 'abcd')
except NoSuchElementException as e:
    print('元素标签未找到:', e)
