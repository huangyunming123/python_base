from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

SERVICE_PATH = "/usr/local/bin/chromedriver"
path = Service(SERVICE_PATH)
browser = webdriver.Chrome(service=path)
browser.get("https://www.baidu.com")
element = browser.find_element(By.ID, 'kw')
# element.send_keys("zzzlecc")
print(element)
find_element = browser.find_element(By.CSS_SELECTOR, '#kw')
print(find_element)
browser_find_element = browser.find_elements(By.CSS_SELECTOR, '.s_ipt')
print(browser_find_element)
