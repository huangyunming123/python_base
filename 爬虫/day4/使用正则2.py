import re

'''
\d 匹配数字 \D  
\s 匹配空字符(空格) \S
\w 字幕数字下划线  \W
^\d 以什么什么开头  [^\d] 不匹配xxx
'''

# str = '''<html><head>Title2123</head></html>'''
# # . 表示1个任意  .* 表多多个  .*?表示 1次满足就好<html>
# findall = re.findall('<.*?>', str)
# print(findall)
# # \d 匹配一个数字 +匹配多个
# print(re.findall('\d+', str))

# re.M 允许换行匹配
# content = '''001-香橙战宝-00
# 002-菠萝战宝-90
# x003-小果战宝果园-80
# 004-果园天尊-70x'''
# # for item in re.findall('^\d+', content, re.M):
# #     print(item)
# #
# # for item in re.findall('\d+$', content, re.M):
# #     print(item)
# print(re.findall('[香橙菠萝果园]', content))
# print(re.findall('香橙|菠萝|果园', content))

# 正则分组
# msg = '''001-香橙战宝-00;
#  002-菠萝战宝-90,
#  x003-小果战宝果园-80,
#  004-果园天尊-70x'''
# print(re.findall('(.*),', msg, re.M))
# #[]是为了分隔符  \s* 是为了分隔符有空格
# print(re.split('[,.;。\s]\s*', msg))


content = '''<a href="https://www.baidu.com/a2121212/?page=1">zzz</a>
 <a href="https://www.baidu.com/a2121212/?page=1">lecc</a>
 <a href="https://www.baidu.com/a2121212/?page=1">www</a>
 '''
print(re.findall('/(a\d+)/', content))
data = re.sub(r'/a\d+/', '/a123456', content)
print(data)
