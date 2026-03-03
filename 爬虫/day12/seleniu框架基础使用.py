import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)

browser.get("https://www.baidu.com")

# 截屏
# browser.save_screenshot('百度首页.png')
# 获取当前访问页面的源代码    源代码 会把动态数据也变成静态的
html = browser.page_source
print(html)