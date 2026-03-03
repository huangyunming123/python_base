import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)

browser.get('https://www.36kr.com')

for num in range(1, 10):
    # browser.execute_script(f'window.scrollTo(0,{num * 700})')
    # 相对位置
    browser.execute_script(f'window.scrollBy(0,{num * 700})')
    time.sleep(1)
