# 对列表切片
# 序列切片 list1[a:b:c] a表示起始索引 b表示终止索引(不包含), c表示步长, 每隔c - 1个元素取出一个元素
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
list2 = list1[0:5:1]
list3 = list1[1:8:2]
print(list2)
print(list3)

print('***************************************')
# 默认值 步长默认为1, 起始为0, 结束为元素个数
list4 = list1[::]
print(list4)
print(list1[3::])
print(list1[:5:])
print(list1[::2])

print('***************************************')
# 反向取数据
print(list1[7:2:-1])
print(list1[::-1])  # 列表反向

print('***************************************')
# 对元组和字符串的切片类似


# 序列相加
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = list1 + list2
print(list3)

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
tuple3 = tuple1 + tuple2
print(tuple3)

print('***************************************')

# 序列相乘(重复)
list4 = list1 * 3
print(list4)
