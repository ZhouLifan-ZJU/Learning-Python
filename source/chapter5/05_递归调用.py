# 使用递归打印n次hello 从小到大
def welcome(n):
    if n > 1:
        welcome(n - 1)
    print(f'hello {n} times!')

welcome(10)

print('***************************')


# 使用递归打印n次hello 从大到小
def welcome(n):
    print(f'hello {n} times!')
    if n > 1:
        welcome(n - 1)

welcome(10)

