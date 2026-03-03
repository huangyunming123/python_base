from selenium import webdriver
from selenium.webdriver.chrome.service import Service

PATH = "/usr/local/bin/chromedriver"
s = Service(PATH)
driver = webdriver.Chrome()
driver.get('https://www.baidu.com')
