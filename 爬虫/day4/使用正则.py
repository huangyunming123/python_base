import re

content = '''苹果,是红色的
香蕉,是黄色的
西瓜,是绿色的
乌鸦,是黑色的
乌龟,
'''
# #  '.' 代表任何字符  后面加* 、 + 都是修饰.
# for item in re.findall(r'.色', content):
#     print(item)
# # '.*' 点代表1个 *代表任意多个 合在一起
# for item in re.findall(r',.*', content):
#     print(item)
# # '.+' 加号表示一次或多次
# for item in re.findall(r',.+', content):
#     print(item)
# #?表示0次或1次
# for item in re.findall(r',.?', content):
#     print(item)
content2 = '''
张吱吱,张职责,张纸质,张吱吱吱吱,吱吱吱
# '''
# # r是取消特殊字符  比如 \n  当做正常的字符串来处理
# for item in re.findall(r'.{4}吱{3,5}', content2):
#     print(item)
# content3 = '''<html><head><title>Title123</title></head></html>'''
# for item in re.findall(r'<.*?>', content3):
#     print(item)
# for item in re.findall(r'<.*?>', content3):
#     print(item)
# for item in re.findall(r'.*\,',content):
#     print(item)
match = re.match('苹果', content)
print(match.group())
#正则替换
sub = re.sub('苹果', 'apple', content)
print(sub)
#模型编译
re_compile = re.compile('^1[3-9]\d{9}$')
print(re_compile.findall('18612033115'))
