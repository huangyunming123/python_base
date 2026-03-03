import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)
browser.get('https://www.baidu.com')
# browser.get('https://www.jd.com')
# time.sleep(2)
# browser.close()
# 打开新的标签页
js = 'window.open("https://www.taobao.com")'
browser.execute_script(js)
time.sleep(3)

# 切回百度
browser.switch_to.window(browser.window_handles[0])
time.sleep(1)
# 切回京东
browser.switch_to.window(browser.window_handles[1])
time.sleep(1)
# 关闭当前页
browser.close()
time.sleep(2)
# 切回 关闭
browser.switch_to.window(browser.window_handles[0])
browser.close()
