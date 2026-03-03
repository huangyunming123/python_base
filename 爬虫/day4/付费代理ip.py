import requests

order_secret_id = 'oq6kpwvjb1wcxjo813oo'
order_secret_key = 'c66xrxma96al85459lim2ckv7vz4vx08'
# secret_id = 'u5omw9exjlwseetlzzsy'
# secret_key = 'ckgilx65kvgotbuomzw8jn1cwugkh7n2'
url = 'https://auth.kdlapi.com/api/get_secret_token'

token = 'oar98vcqbbkgqgn71g7cg58jvp'

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
    'Content-Type': 'application/x-www-form-urlencoded'
}
form_data = {
    'secret_id': order_secret_id,
    'secret_key': order_secret_key
}


def getSigture():
    res = requests.post(url, headers=headers, data=form_data)
    print(res.json())
    token = res.json()['data']['secret_token']
    print(token)


def getProxyIp():
    dl_url = 'https://dps.kdlapi.com/api/getdps'
    # dl_url = 'https://dev.kdlapi.com/api/getorderexpiretime'
    dl_form = {
        'secret_id': order_secret_id,
        'sign_type': 'token',
        'signature': token,
        'num': 1
    }
    res = requests.post(dl_url, data=dl_form)
    split = res.text.split('\n')
    print(split)


if __name__ == '__main__':
    # getProxyIp()
    getSigture()