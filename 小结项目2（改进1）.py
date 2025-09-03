# 采集一个人的身高，体重，年龄，性别。告诉ta，自己的体脂率是否在正常的范围之内
# 先做功能分析。输入：身高，体重，年龄，性别
# 处理数据：计算体脂率，判断是否正常
# 输出：告诉用户是否正常
# BMI = 体重（kg）/ （身高^2）（米）
# 体脂率 = 1.2 * BMI +0.23 * 年龄 -5.4 -10.8 * 性别（男：1，女：0）
# 正常体脂率，男性15%-18%，女性25%-28%

# 输入数据（添加容错处理）
gender = input("请输入你的性别（男 or 女）：")
Height = float(input("请输入你的身高（米）: "))
Weight = float(input("请输入你的体重（千克）："))
age = int(input("请输入你的年龄（岁）："))

if 0 < Height < 3 and 0 < age < 150:
# 如果符合标准，处理数据
    BMI = Weight / (Height * Height)
    Tizhi = 1.2 * BMI + 0.23 * age - 5.4
    if gender == "男":
        Tizhi = Tizhi - 10.8
        if 15 < Tizhi < 18:
            print(f'作为男性，你的体脂率为{Tizhi:.2f}%，体脂率正常')
        else:
            print(f'作为男性，你的体脂率为{Tizhi:.2f}%，不正常') #.2:指定了精度 (precision)，对于浮点数而言，它表示小数点后保留两位
    else:
        if 25 < Tizhi < 28:
            print(f'作为女性，你的体脂率为{Tizhi:.2f}%，体脂率正常')
        else:
            print(f'作为女性，你的体脂率为{Tizhi:.2f}%，不正常')
else:
    print("数据不满足需求")