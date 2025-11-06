print('**********************************************')

print(True and True)
print(True and False)
print(False and False)

print('**********************************************')

print(8 > 7 and 7 > 6)

# and 具备“逻辑短路”能力
print(False and 3 / 0)
print(3 > 9 and 3 > 1)
# print(3 / 0 and False)    # 3 / 0报错


print('**********************************************')

# and 返回值不一定是bool类型，它返回的是某个参与计算的值本身
# 规则: and会先看左边，左边为“假”，直接返回左边，否则返回右边
# 备注: 若参与and运算的值不是bool类型，会自动转换为bool，然后再进行逻辑操作
print(2 - 2 and 7 > 6)
print(True and 3 / 1)
print(3 + 3 and 3 / 1)

print('**********************************************')

print(True or True)
print(True or False)
print(False or False)

print('**********************************************')

print(8 > 7 or 7 > 6)

# and 具备“逻辑短路”能力
# print(False or 3 / 0) # 报错
print(3 > 9 or 3 > 1)

print('**********************************************')

# or 返回值不一定是bool类型，它返回的是某个参与计算的值本身
# 规则: or会先看左边，左边为“真”，直接返回左边，否则返回右边
# 备注: 若参与or运算的值不是bool类型，会自动转换为bool，然后再进行逻辑操作
print(2 - 2 or 7 > 6)
print(True or 3 / 1)
print(3 + 3 or 3 / 1)

print('**********************************************')
# not 一定返回bool
print(not 0)
print(not 3 > 2)