def welcome():
    print('welcome to Lifan restarant!')
    print('There you can buy many dilicious foods!')


def order(num, dish):
    print(f'You have ordered {num} {dish}!')
    print(f'{dish} is very dilicious!')


welcome()

#位置参数
order(2, 'hamberger')

# 关键字参数，关键字参数不挑顺序，可以在任意位置写参数的值，且关键字参数赋值时一般不加空格，使用关键字参数时候，位置参数必须在关键字参数之前
order(num=3, dish='pizza')

# 使用时注意，位置参数必须放在关键字参数之前，否则程序会报错
# order(num=2, 'orange') #报错
order(3, dish='apple') #可以执行
