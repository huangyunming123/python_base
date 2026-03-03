'''

一些网站会检测你的浏览器插件 从而限制访问

'''
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
# 创建浏览器配置对象  不一定所以的都可以通过这种方式 来通过检测
options = webdriver.ChromeOptions()
options.add_argument('--disable-blink-features=AutomationControlled')

browser = webdriver.Chrome(service=s,options=options)
# 这个网站可以检测你的哪些选项没有被通过
browser.get('https://bot.sannysoft.com/')
time.sleep(10)
browser.quit()