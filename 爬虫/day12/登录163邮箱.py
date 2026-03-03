import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class LoginEmail:
    def __init__(self):
        SERVICE_PATH = "/usr/local/bin/chromedriver"
        path = Service(SERVICE_PATH)
        self.browser = webdriver.Chrome(service=path)

    def open_mail(self, url):
        self.browser.get(url)
        time.sleep(1)

    def login_mail(self, uname, pwd):
        wait_obj = WebDriverWait(self.browser, 10)
        print('开始登录')
        iframe = wait_obj.until(expected_conditions.presence_of_element_located(
            (By.XPATH, "//div[@id='loginDiv']/iframe[@scrolling='no']")))
        # iframe = self.browser.find_element(By.XPATH, "//div[@id='loginDiv']/iframe[@scrolling='no']")
        self.browser.switch_to.frame(iframe)
        self.browser.find_element(By.XPATH, "//input[@name='email']").send_keys(uname)
        self.browser.find_element(By.XPATH, "//input[@name='password']").send_keys(pwd)
        self.browser.find_element(By.XPATH, '//a[@id="dologin"]').click()
        time.sleep(10)

    def close(self):
        self.browser.quit()


if __name__ == '__main__':
    email = LoginEmail()
    email.open_mail('https://mail.163.com/')
    email.login_mail('zzzlecc', 'wjt666666.')
