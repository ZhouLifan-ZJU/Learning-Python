# 字符串中的字符不可以修改
msg = 'welcome to python'
print(msg[0],msg[-1])
# msg[0] = 'a'    # 报错

# index方法: 获取指定字符的第一次出现的下标, 返回值为索引
print(msg.index('l'))

# split方法: 将字符串按照指定字符进行分割, 返回值一个列表
print(msg.split(' '))

# 字符替换, 不修改原字符串, 返回修改后的字符串
print(msg.replace('o', 'O'))

# 字符统计个数
print(msg.count('o'))

print('***************************************')

# strip方法: 从某个字符串中删除指定的字符, 从两端开始删除, 直到遇到第一个不在指定字符串中的字符就停下, 删除的字符部分顺序
msg = '666welcome to python666'
res = msg.strip('6')
print(res)

msg = '1234welcome to python1234'
res = msg.strip('12345')
print(res)

msg = '    welcome to python    '
res = msg.strip(' ')
print(res)

# 循环访问字符串元素
msg = 'welcome to python'
for item in msg:
    print(item)

print('***************************************')
