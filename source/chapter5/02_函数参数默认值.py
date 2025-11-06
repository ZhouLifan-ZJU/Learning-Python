# 默认参数必须放在必选参数的后面，也就是说，某个形参一旦设置了默认值，那么它后面的所有形参也必须要写默认值


# 定义函数（设置默认值）
def greet(name, gender, age, height, msg='hello'):
    print(f'I am {name}, gender is {gender}, age is {age}, height is {height}.')
    print(f'I want to say {msg}!')

# 使用
greet('Lifan', 'man', 25, 175, 'hi')
greet('Lifan', 'man', 25, 175)
greet('Lifan', 'man', 25, 175, msg='good afternoon')

# 使用end参数
print("The program is done!", end='\n')
print("The program is done!", end='!!!!!!!!!!!!!!')