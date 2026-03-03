import requests
import retrying

url = 'https://yjcclm.com/'


@retrying.retry(stop_max_attempt_number=3)
def get_html_data(url):
    print("重新连接...")
    response = requests.get(url, verify=False)
    assert response.status_code == 200, '状态码不正确'
    return response


if __name__ == '__main__':
    get_html_data(url)
