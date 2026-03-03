import re

content = '你好helloworld师姐1三 '

# r 的目的是防止转义 确保全部输出
findall = re.findall(r'[\u4e00-\u9fa5]+', content)
print(findall)
