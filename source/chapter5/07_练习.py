# 需求: 完成一个健身挑战赛程序

# 实现
def calc_total(nums):
    '''
    计算总运动量（个）
    :param nums: 每一天的运动量 (可变参数)
    :return:总运动量（个）
    '''
    # 备注: nums的类型是元组, sum是内置函数, 可以对元组中的数据求和
    return sum(nums)


def calc_avg(total, days=7):
    '''
    计算平均值
    :param total: 总运动量
    :param days: 每周天数
    :return: 平局每日的运动量
    '''
    return float(total / days)


def check_success(total, goal=120):
    '''
    计算每周的运动量是否达标
    :param total: 每周的运动量
    :param goal: 每周的目标运动量 (默认值为120)
    :return: 是否达标
    '''

    print(f"⚠️本次挑战的目标运动次数为: {goal}次!")
    if total >= goal:
        return '✅恭喜! 挑战成功!'
    else:
        return '❌抱歉! 挑战失败!'


def challenge_game(title, duration):
    '''
    运动挑战赛
    :param title:挑战赛名称
    :param duration:挑战赛持续时间
    :return:规定时间内，运动量是否达标，是否完成挑战赛
    '''
    print(f'🌟【{title}】【{duration}天】挑战赛 (请输入每天的数量)')

    nums = []
    for i in range(duration):
        nums.append(int(input(f'第{i + 1}天: ')))

    # 计算总数
    total = calc_total(tuple(nums))
    print(f'🔔您的本次挑战运动的总次数为: {total}次!')

    # 计算平均值
    average = calc_avg(total, duration)
    print(f'🔔您的本次挑战运动的每日平均次数为: {average:.2f}次!')

    # 判断是否完成了挑战赛
    result = check_success(total)
    print(result)

def main():
    '''
    挑战赛程序入口
    :return: 无
    '''

    print('🚀请给出挑战赛的名称以及挑战天数, 我可以据此帮你指定计划!')
    title = input('🎯请输入名称: ')
    duration = int(input('⏱️请输入挑战时间: '))
    challenge_game(title, duration)

main()
