def add(n1, n2):
    print(f'收到了: {n1}, {n2}')
    # 无显示返回，则返回值为None，None是一个空的字面量

result = add(1, 2)
print(result)


print('***************************************')


def add(n1, n2):
    print(f'收到了: {n1}, {n2}')
    return n1 + n2

result = add(1, 2)
print(result)


print('***************************************')

res = print('hello')
print(res)  #print 函数返回值为None，也就是说没有返回值