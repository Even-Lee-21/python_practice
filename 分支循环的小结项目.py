# 用户输入一个三位数，判定是否为水仙花数
# 百位数的3次方 + 十位数的3次方 + 个位数的3次方 = 数值本身
try:
    num_str = input("请输入一个三位数，我会判断这是否是水仙花数：")
    num = int(num_str)
    if 100 <= num <= 999:# 求百位数a，十位数b，个位数c
        a = num // 100
        b = ( num // 10 ) % 10
        c = num % 10
        if a **3  + b **3 + c **3 == num:
            print("这是一个水仙花数")
        else:
            print("这不是一个水仙花数")
    else:
        print("错误：您输入的不是一个三位数。")

except ValueError:
    # 如果输入的是非数字，给出提示
    print("错误：输入无效，请输入一个有效的整数。")

# 给定一个数值让用户来猜测数字是什么
# 如果数值相等，则显示正确，程序结束。若错误，给出提示，大了就提示输入的数据大于给定数据，小了就提示输入的数据小于给定数据，直至猜对为止
result = 56
while True:
    try:
        num_str = input("请输入一个整数用于猜测：")
        num = int(num_str)
        if num > result:
            print("你输入的数据大于答案,再试一次")
        elif num < result:
            print("你输入的数据小于答案，再试一次")
        else:
            print("恭喜你，猜对了")
            break

    except ValueError:
        print("错误：输入无效，请输入一个有效的整数。")