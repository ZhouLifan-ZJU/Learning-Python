# args接受可变位置参数，kwargs接受可变关键字参数
def test(*args, **kwargs):
    print(args)
    print(kwargs)


test('Lifan', 'man', age=25, height=175)

print('*********************************************')


# args接受可变位置参数，kwargs接受可变关键字参数，也可以和其他参数一起使用
# args接受元组，kwargs接受字典
def test1(hometown, *args, school='Zhejiang University', **kwargs):
    print(f'My hometown is {hometown}')
    print(f'My name is {args[0]} and my gender is {args[1]}!')
    print(f'My age is {kwargs['age']} and my height is {kwargs['height']}')
    print(f'My School is {school}')


test1('Henan', 'Lifan', 'man', age=25, height=175)
