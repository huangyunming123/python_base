import hashlib

md5 = hashlib.md5()

md5.update('zzzlecc'.encode('utf-8'))
print(md5.hexdigest())