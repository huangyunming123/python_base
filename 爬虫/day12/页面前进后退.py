import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
browser = webdriver.Chrome(service=s)
browser.get('https://www.baidu.com')
time.sleep(2)

browser.get("https://www.jd.com")
time.sleep(2)
browser.back()
time.sleep(1)
browser.forward()
time.sleep(1)