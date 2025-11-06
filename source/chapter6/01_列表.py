# 定义有内容的列表
from operator import index

list1 = [11, 22, 33, 44, 55]
print(list1, type(list1))

# 正负索引，从左往右从 0 开始, 从右往左从 -1 开始
print(list1[0])
print(list1[-1])

# 嵌套列表
list2 = [1, 2, 3, 4, ['Lifan', 'Xiaoyu'], 5]
print(list2[4][1])
# print(list2[4][2])    # 访问失败, 列表越界

# 基本操作方法
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]

print('***************************************')
nums.append(10)
print(nums)

# 在下标处插入元素
nums.insert(0, 0)
print(nums)

# 尾部追加可迭代对象, 以此取出内容并追加到列表尾部
nums.extend(range(11, 16))
print(nums)

# 尾部追加
nums.extend('Lifan Zhou')
print(nums)

# 删除对应下标的元素, 并将元素返回
nums.pop(0)
print(nums)

# 删除第一个值为入参的元素
nums.remove('L')
print(nums)

# 常用方法
print('***************************************')
# .index(值)通过值查找第一次出现的索引
fruits = ['apple', 'banana', 'watermelon']
print(fruits.index('watermelon'))

# count(值) 统计值出现的次数
nums = [10, 20, 10, 30, 10, 50]
print(nums.count(10))

# .reverse() 反转列表, 无返回值
print(nums)
nums.reverse()
print(nums)
# print(nums.reverse()) # 错误用法, .reverse()无返回值, 直接操作原列表对象


# .sort(reverse=bool) 对列表排序, reverse 默认False, 默认从小到大排序
nums.sort()
print(nums)
nums.sort(reverse=True)
print(nums)

# 常用内置函数
print('***************************************')
# sorted(数据容器, reverse=bool) 对容器排序, 默认从小到大, 不会改变原容器, 返回值是排序后的容器
list3 = [1, 8, 6, 4, 7, 9, 3, 2, 5]
list4 = sorted(list3, reverse=True)
print(list4)

# len(数据容器) 获取容器中元素的个数, 返回值: 元素个数
len_list3 = len(list3)
print(len_list3)

# max(数据容器) 获取容器中元素的最大值, 返回值: 最大值
max_list3 = max(list3)
print(max_list3)

# sum(数据容器) 求和, 返回值: 和, 字符串不能使用sum
sum_list3 = sum(list3)
print(sum_list3)


# 遍历方法
score = [80, 75, 90, 98, 66, 58]
print('***************************************')
# while循环遍历
score_index = 0
while score_index < len(score):
    print(score[score_index])
    score_index += 1

print('***************************************')
# for 循环遍历, 该方法最常用
for item in score:
    print(item)

print('***************************************')
# for 循环遍历
for item_index in range(len(score)):
    print(score[item_index])

print('***************************************')
# for 循环遍历
for item_index, item in enumerate(score):
    print(item_index, item)

print('***************************************')
# for 循环遍历 start参数给出其实编号, 实际访问元素时使用元素索引而不使用这个编号, 这个编号只是给操作者观察使用
for item_index, item in enumerate(score, start=5):
    print(item_index, item)
print('***************************************')
print(score[5])