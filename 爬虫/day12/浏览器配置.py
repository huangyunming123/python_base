import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
# 创建浏览器配置对象  不一定所以的都可以通过这种方式 来通过检测
options = webdriver.ChromeOptions()
# webdriver
options.add_argument('--disable-blink-features=AutomationControlled')

# 禁止图片加载
# prefs = {"profile.managed_default_content_settings.images": 2}
# options.add_experimental_option('prefs', prefs)

# 设置UA 一些网站只允许IE来爬  的使用可以设置一下UA
user_agent = 'abc'
# options.add_argument(f'user-agent={user_agent}')
options.add_experimental_option('useAutomationExtension',False)
options.add_experimental_option('excludeSwitches',['enable-automation'])



browser = webdriver.Chrome(service=s, options=options)
browser.get('https://www.baidu.com/')
time.sleep(15)