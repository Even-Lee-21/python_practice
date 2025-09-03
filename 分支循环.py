# if 语法
# 单分支判断

age = 17
if age >= 18:  # if语句使用缩进来进行确认代码块
    print("你已经成年")
    print("你可以去上网")
print("------此节结束------")

# 双分支判断
age = 18
if age >= 18:
    print("你已经成年")
else:
    print("你还没有成年")
print("------此节结束------")

# 简单练习案例1,根据分数区间，打印出相对应的等级，90-100优秀，80-89良好，60-79及格，0-59不及格
score = 69
if 90 <= score <= 100:
    print("优秀")
else:
    if 80 <= score <= 89:
        print("良好")
    else:
        if 60 <= score <= 79:
            print("及格")
        else:
            if 0 <= score <= 59:
                print("不及格")
# 以上代码可阅读性很差，运用了多层if嵌套，执行效率低
print("------此节结束------")

# elif 语句,多分枝选择语句,不需要多次判断。
score = 95
if 90 <= score <= 100:
    print("优秀")
elif 80 <= score <= 89:
    print("良好")
elif 60 <= score <= 79:
    print("及格")
elif 0 <= score <= 59:
    print("不及格")
print("------此节结束------")

# while循环
num = 0
condition = True
while condition:
    print("你好")
    num += 1
    print(num) # 是一个计数器，当num == 10的时候就会停止
    # 只要修改了这个条件，那么就不会继续循环执行
    if num  == 10:
        condition = False
print("------此节结束------")

# while...else
num = 0
while num < 10:
    num += 1
    print(num)
else: # 只要不满足条件，就运行else
    print("整个循环结束")
print("------此节结束------")

# for语句,适用于重复性操作，更多的是遍历一个集合
notice = "你好我的崽崽"
for c in notice:
    print(c)
pets = ["小狗","小猫","小猪"]
for name in pets:
    print(name)
#   break 如果使用了break，则运行到此处时直接退出循环，else也不会执行
else:
    print("遍历结束")
print("------此节结束------")

# 循环案例2，字符取反,反向打印字符
notice = "你好我的崽崽"
result = ""
for c in notice:
    result = c + result #运用了拼接的思想
print(result)
print("------此节结束------")

# 循环案例3，打印1-100之间的所有偶数
for c in range(1,101): # range()函数是左闭右开，所以此范围是数学上的1-100
    if c % 2 == 0:
        print(c)
print("------此节结束------")

# 循环案例4，打印1-100之间所有的奇数平方
for c in range(1,101):
    if c % 2 == 1:
        print(c**2)
print("------此节结束------")

# 循环案例5，用户输入数值num,打印1-100之间能被这个数整除的数值
num_str = (input("请输入一个1-100之间的整数值："))
num = int(num_str)
for value in range(1,101):
    if value % num == 0:
        print(value)
print("------此节结束------")

# break和continue的作用
"""
break打断本次循环，跳出整个循环
continue结束本次循环，继续执行下次循环
"""
for i in range(1,11):
    if i == 6:
        break
    print(i) # 输出1，2，3，4，5

for i in range(1,11):
    if i == 6:
        continue
    print(i) # 输出1-10中除了6的数字
print("------此节结束------")

# break 和 continue 案例1
# 做一个加法计算器，让用户输入2个数值，输出对应的和。要求：用户如果不退出这个程序，则输出完毕之后，继续让用户使用，如果用户的输入有误，则给出错误提示，让用户从头开始输入数值
# --- 案例1: 循环加法计算器 ---

print("可以随时输入 'q' 来退出程序。")
while True:  # 启动一个无限循环，让程序持续运行
    # --- 获取第一个数值 ---
    try:
        num1_str = input("请输入第一个数值: ")
        # 1. 检查用户是否想退出
        if num1_str == 'q':
            break  # 如果是 'q'，立即跳出整个 while 循环
        num1 = float(num1_str)

    except ValueError:
        # 如果转换失败（用户输入了非数字），则给出提示
        print(">> 错误：输入无效，请输入一个数字。请从头开始。")
        continue  # 立即跳过本次循环的剩余部分，直接开始下一次循环
    # --- 获取第二个数值 ---
    try:
        num2_str = input("请输入第二个数值: ")
        # 2. 再次检查用户是否想退出
        if num2_str == 'q':
            break  # 同样，跳出整个 while 循环
        num2 = float(num2_str)

    except ValueError:
        print(">> 错误：输入无效，请输入一个数字。请从头开始。")
        print("-" * 30)
        continue  # 再次使用 continue，跳过本次循环，开始新的计算

    # --- 计算和输出 ---
    # 如果代码能执行到这里，说明两个数值都已成功获取
    result = num1 + num2
    print(f"计算结果: {num1} + {num2} = {result}")
print("------此节结束------")

# 打印九九乘法表(外层循环一次，内层全部循环)
for num in range(1,10):
    nums = range(1,num + 1)
    for n in nums:
        print("%d * %d = %d" % (n, num, n * num),end="\t")
    print("")


"""
在编程中，try...except 做的是这件事：它让你的程序在遇到错误时不会直接崩溃，而是可以执行你预设好的补救措施。

try:
    # 尝试执行这里的代码块
    # 这部分代码被认为是“有风险的”
    # 比如：进行数学计算、读取文件、转换用户输入等
    ...
except [错误类型]:
    # 如果在 try 代码块中发生了“指定类型”的错误
    # 就立即跳转到这里执行代码，而不会让程序崩溃
    ...
    
没有 try...except 的版本 (很脆弱 😟):
age_str = input("请输入你的年龄: ")
age = int(age_str)  # 如果用户输入 "abc"，程序到这里就会立刻崩溃！
print(f"你明年就 {age + 1} 岁了。")
当运行这段代码并输入 "abc" 时，会看到一个刺眼的 ValueError，程序直接终止。

有了 try...except 的版本 (很健壮 😊):
try:
    age_str = input("请输入你的年龄: ")
    age = int(age_str)  # 监控这句代码，因为它有风险
    print(f"你明年就 {age + 1} 岁了。")

except ValueError:
    # 如果 try 块中发生了 ValueError，就执行这里的代码
    print("输入无效！请输入一个有效的数字年龄。")
    
一个 try 代码块后面可以跟多个 except 块，来处理不同类型的“意外”。
try:
    numerator = 100
    denominator_str = input("请输入一个除数: ")
    denominator = int(denominator_str)
    result = numerator / denominator
    print(f"100 除以 {denominator} 的结果是 {result}")

except ValueError:
    # 捕获用户输入非数字的错误
    print("错误：请输入一个有效的整数！")

except ZeroDivisionError:
    # 捕获用户输入0，导致除以零的错误
    print("错误：除数不能为零！")
    
有时候你不仅想知道发生了什么类型的错误，还想看看具体的错误信息是什么。可以使用 as 关键字。
try:
    # ... 一些可能出错的代码 ...
    x = 1 / 0
except Exception as e:
    # 将捕获到的异常对象赋值给变量 e
    print(f"程序发生了一个错误！")
    print(f"错误类型是: {type(e)}")
    print(f"详细信息是: {e}")
输出会是：

程序发生了一个错误！
错误类型是: <class 'ZeroDivisionError'>
详细信息是: division by zero

Exception 是一个通用的错误类型，它几乎可以捕获所有类型的错误。作为一个好习惯，你应该尽量捕获更具体的错误类型（如 ValueError），而不是总是用宽泛的 Exception

完整的 try...except...else...finally 结构
这是一个完整的“应急预案”结构，每个部分都有明确的职责。

try: 🛡️ 风险区 - 放置可能出错的代码。
except: 💥 应急方案 - 出错了怎么办。
else: ✅ 成功路径 - 只有在 try 块完全没有出错的情况下才会执行。
finally: 🧹 必定执行 - 无论是否发生错误，这部分代码最后总会被执行，通常用于做一些“清理”工作（比如关闭文件）。

try:
    print("--- 文件读取程序 ---")
    file = open("my_non_existent_file.txt", "r") # 尝试打开一个不存在的文件
    content = file.read()

except FileNotFoundError:
    print("💥 错误：文件未找到！")

else:
    # 如果 try 成功了 (即文件找到了并且成功打开)
    print("✅ 文件内容读取成功：")
    print(content)

finally:
    # 无论成功还是失败，最后都要执行
    print("\n🧹 程序执行完毕，正在进行清理工作...")
    # 假设这里有关闭文件、释放资源等操作
    # if 'file' in locals() and not file.closed:
    #     file.close()
    #     print("文件已关闭。")
    
总结：
核心目的：try...except 是为了防止程序因可预见的错误而崩溃，让程序更健壮。
基本用法：把有风险的代码放进 try 块，把处理错误的备用方案放进 except 块。
要具体：尽量在 except 后面指定明确的错误类型（如 ValueError），避免使用过于宽泛的 except:。
else 和 finally：else 是“没出错才做的事”，finally 是“不管怎样都得做的事”。
"""
