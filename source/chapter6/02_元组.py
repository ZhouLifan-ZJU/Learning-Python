# 元组和列表类似, 特点是元素不可修改 列表: 增删改查 元组:查 元组是一种只读数据

# 定义元组
tuple1 = (1, 2, 3, 4, 5)
tuple2 = ('Lifan', 'Xiaoyu', 'Kunkun')
print(type(tuple1))
print(tuple1)

print(tuple2[1])
print(tuple2[-1])

print('***************************************')
# 定义只有一个元素的元组和空元组
t0 = ()
t1 = ('Lifan Zhou',)
t11 = ('Lifan Zhou')
print(t0)
print(t1)
print(t11)
print(type(t1))
print(type(t11))

print('***************************************')
# sorted函数, 返回值是排序后的列表
tuple_to_sort = (1, 5, 9, 6, 3, 4, 7)
sorted_tuple = tuple(sorted(tuple_to_sort))
print(sorted_tuple)

print('***************************************')


# 实际开发过程中的元组, 不一定是我们自己定义的, 比如函数的可变参数*args就是一个元组
def demo(*args):
    return sum(args)


print(demo(20, 30, 40))

print('***************************************')
# 定义函数时, 使用*args(变量不一定非要用args, 比如写成*data也可以)打包参数, 将收到的多个参数打包为元组
def test(data):
    print(f'我是test函数, 我收到的参数是: {data}')
    print(type(data))

list1 = [100, 200, 300]
tuple1 = (1, 2, 30)

# 正常调用, 可以传入列表或者元组
test(list1)
test(tuple1)


# 定义函数时, 使用*args(变量不一定非要用args, 比如写成*data也可以)打包参数, 将收到的多个参数打包为元组
def test(*data):
    print(f'我是test函数, 我收到的参数是: {data}')
    print(type(data))

list1 = [100, 200, 300]
tuple1 = (1, 2, 30)

# 不解包传入参数, 无论何种类型均被打包成元组
test(list1)
test(tuple1)

# *解包操作, 对元组或者列表解包后, 再传递参数
test(*list1)
test(*tuple1)
