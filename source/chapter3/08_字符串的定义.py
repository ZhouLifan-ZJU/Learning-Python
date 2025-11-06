# 单引号和双引号不能直接换行，三单引号和三双引号可以换行

message1 = '单引号不能换行\n'
message2 = '双引号不能换行\n'
message3 = '''三单引号可以换行
换行\n'''
message4 = """三双引号可以换行
换行\n"""

print(message1, message2, message3, message4)
