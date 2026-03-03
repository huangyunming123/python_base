from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

SERVICE_PATH = "/usr/local/bin/chromedriver"
path = Service(SERVICE_PATH)
browser = webdriver.Chrome(service=path)
# browser.get('https://movie.douban.com/top250')
# elements = browser.find_elements(By.CSS_SELECTOR, '.item')
# print(elements)
# elements = browser.find_elements(By.XPATH, "//div[@class='item']")
# print(elements)

# elements = browser.find_elements(By.PARTIAL_LINK_TEXT, "肖申克")  # 模糊查
# print(elements)
# browser.find_elements(By.LINK_TEXT, "肖申克")  # 精确查  匹配标签

# 找标签
# result = browser.find_element(By.TAG_NAME, 'h1')
# print(result.text)
#
# element = browser.find_elements(By.PARTIAL_LINK_TEXT, "豆瓣电影")
# print(element.text)


browser.get("https://www.baidu.com")
# result = browser.find_element(By.LINK_TEXT, '下载豆瓣 App')  # 不知道为什么有的可以用
# print(result.get_attribute('href'))
cookie = browser.get_cookies()
print(cookie)
cookieDict = {x['name']: x['value'] for x in cookie}
print(cookieDict)
# 设置cookie
# browser.add_cookie({'name':'安娜'})
# 删除cookie
# browser.delete_cookie('cookie_name')
# browser.delete_all_cookies()
