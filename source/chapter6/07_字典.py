# 对应关系: 键(key) 与 值(value)的对应关系, key不能重复, 若出现重复, 后写会覆盖前写, 字典是一种以键找值的一种数据结构

# 集合定义, key必须是不可变数据类型(比如不可以使用列表作为键值, 因为列表不可哈希操作, 哈希值是固定的, 原值必须固定不可修改), value可以是任意类型
dict1 = {'Lifan': 98, 'Xiaoyu': 99}
dict2 = {}
print(type(dict1), dict1)
print(type(dict2), dict2)

print('**************************************************************************')
# 字典可以嵌套
student_dict = {
    2025001: {
        'name': 'Lifan',
        'age': 25,
        'score': 98
    },
    2025002: {
        'name': 'Xiaoyu',
        'age': 18,
        'score': 99
    }
}
print(type(student_dict), student_dict)

print('**************************************************************************')
# 查询

# 直接取值, 若key不存在则报错
# result = student_dict[2025003]    # 报错, 提示2025003键值不存在
result = student_dict[2025001]
print(result)

# 安全取值
result1 = student_dict.get(2025002)
result2 = student_dict.get(2025003, 'sorry, this key is none')  # 若不存在, 返回None, 或者也可以自己指定返回内容
print(result1)
print(result2)

# 修改与新增, 字典中有key则修改, 没有key则新增
student_dict[2025003] = {
    'name': 'Kunkun',
    'age': 2,
    'score': 60
}

student_dict[2025002] = {
    'name': 'Xiaoyu',
    'age': 18,
    'score': 100
}

print(student_dict)

print('**************************************************************************')
# 删除
# 删除指定key对应的键值对
del student_dict[2025003]
print(student_dict)

# 删除指定key对应的键值对, 并返回这个key对应的value
result = student_dict.pop(2025002)
print(result)
print(student_dict)

print('**************************************************************************')
# 清空
student_dict.clear()
print(student_dict)

print('**************************************************************************')
# keys, values, items方法, 返回列表
student_dict = {
    2025001: {
        'name': 'Lifan',
        'age': 25,
        'score': 98
    },
    2025002: {
        'name': 'Xiaoyu',
        'age': 18,
        'score': 99
    }
}

keys = student_dict.keys()
print(keys)

values = student_dict.values()
print(values)

items = student_dict.items()
print(items)

print('**************************************************************************')
# 遍历, 同样的, 由于没有下标, 智能使用for循环进行遍历, 以下的两种写法均可以执行
for key in student_dict:
    print(f'学号{key}的个人信息为{student_dict[key]}')

for key in student_dict.keys():
    print(f'学号{key}的个人信息为{student_dict[key]}')