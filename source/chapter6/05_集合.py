# 集合 set: 可变集合 frozenset: 不可变集合 集合内元素不可重复, 使用花括号{}定义, 集合元素没有顺序区分
# 关键特点: 无序不重复的数据结构

# 定义有内容的集合, 两种定义方法, 使用set()或者花括号直接定义
s1 = set({1, 2, 3, 4, 5, 6, 6, 7, 7, 8, 8, 9, 9})
s2 = {'hello', 'Lifan', 'hi', 'Zhejiang University', 'hi'}
print(type(s1), s1)
print(type(s2), s2)

s2.add('Xiaoyu')
print(s2)

print('**************************************************************************')
# 定义有内容的不可变集合
s1 = frozenset({1, 2, 3, 4, 5, 6, 6, 7, 7, 8, 8, 9, 9})
s2 = frozenset({'hello', 'Lifan', 'hi', 'Zhejiang University', 'hi'})
s3 = frozenset('hello')  # 入参可以为字符串, 集合中的元素为字符
print(type(s1), s1)
print(type(s2), s2)
print(type(s3), s3)

# s2.add('Xiaoyu')    # 报错, 集合内容不可以修改

# 不能使用{}定义空集合, {}用来定义空字典, 使用set()或者frozenset()定义空集合
s4 = set()
s5 = frozenset()
s6 = {}  # 错误定义为空字典
print(type(s4), s4)
print(type(s5), s5)
print(type(s6), s6)

print('**************************************************************************')
# 集合中不可以嵌套可变集合, 但可以嵌套不可变集合
# 通俗来说只有'不可变'的东西, 才能安全的放进集合里
s1 = {1, 2, 3, 4, 5}
s2 = frozenset({6, 7, 8, 9})

l1 = [11, 22, 33]
t1 = ('hello', 'welcome')

# s3 = {11,22,33,s1}    # 报错, s1是可变, 比如可以再增加集合元素

s3 = {11, 22, 33, s2}  # 可以运行

# s3 = {11,22,33,l1}    # 报错, l1是可变, 比如可以再增加集合元素

print(s3)

print('**************************************************************************')
# 增删改查
# 增
# .add() 向集合中添加元素
set1 = {1, 2, 3}
set1.add(4)
print(set1)

# .update() 向集合中批量添加元素, 接收可迭代对象, 列表, 元组, 集合等等, 无返回值
# 以下三种方式均可一向集合中添加5, 6两个元素, 效果相同
set1.update([5, 6])
set1.update((5, 6))
set1.update({5, 6})
# set1.update(5, 6)   # 报错, int不是可迭代对象
print(set1)

# 删
# .remove(元素) 从集合中删除指定元素, 若元素不存在会报错, 无返回值
# .discard(元素) 从集合删除指定元素, 若元素不存在, 不会报错, 无返回值
# .pop() 从集合中移除任意元素, 返回移除的那个元素, 比如可以用于随机点名
# .clear() 清空元素, 无返回值

# 改
# .remove()和.add()组合实现修改操作, 由于没有下标, 因此无法使用.replace()直接修改, 不具备按位置访问元素的能力

# 改
# 不能通过下标访问元素

print('**************************************************************************')

# 常用方法介绍
# setA.difference(setB) 从setA中删除setB中存在的元素, 返回删减后的集合
setA = {1, 2, 3, 4, 5}
setB = {4, 5}
setC = setA.difference(setB)
print(setC)

# 常用方法介绍
# setA.difference_update(setB) 从setA中删除setB中存在的元素, 保留特有的元素, 无返回值
setA = {1, 2, 3, 4, 5}
setB = {4, 5}
setA.difference_update(setB)  # 该方法无返回值
print(setA)

# setA.union(setB) 合并两个集合, 返回合并后的新集合
setA = {1, 2, 3, 4, 5}
setB = {6, 7}
setC = setA.union(setB)
print(setC)

# A.issubset(B)是否是子集                        返回bool值
# A.issuperset(B)是否是超集                      返回bool值
# A.isdisjoint(B)判断集合A和B是否没有交集          返回bool值
setA = {1, 2, 3, 4, 5}
setB = {4, 5}
setC = {6, 7}

print(setA.issuperset(setB))
print(setB.issubset(setA))
print(setB.isdisjoint(setC))

print('**************************************************************************')
# 集合运算
setA = {1, 2, 3, 4, 5, 6}
setB = {4, 5, 6, 7, 8, 9}

# 并集
setC = setA | setB
print(setC)

# 交集
setD = setA & setB
print(setD)

# 差集
setE = setA - setB
print(setE)

# 对称差集
setF = setA ^ setB
print(setF)

print('**************************************************************************')
# 集合遍历, 几个由于没有元素下标, 不可用while循环进行遍历, 可以使用for循环遍历
for item in setA:
    print(item)