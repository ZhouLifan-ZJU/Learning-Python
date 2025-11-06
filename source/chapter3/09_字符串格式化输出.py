name = "Lifan"

gender = 'man'

age = 25

height = 175.00

weight = 72.50

# 写法一 直接用加号进行拼接
info1 = 'I am ' + name + ', sex is ' + gender

print(info1)

# 写法二 使用占位符，类似c语言
info2 = 'I am %s, sex is %s, height is %.2f, weight is %.2f' % (name, gender, height, weight)

print(info2)

# 写法三 f-string 最推荐的方式
info3 = f'I am {name}, sex is {gender}, height is {height}, weight is {weight}'

print(info3)