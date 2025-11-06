age = int(input('请输入你的年龄: '))

if age  >= 18:
    print("你已经是成年人了!")
elif age >= 0 and age < 18:
    print("你现在未成年!")
else:
    print("不可能, 绝对不可能")
