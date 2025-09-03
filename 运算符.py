# 主要包括 算术运算符、符号运算符、比较运算符、逻辑运算符
# 加法 + 运算符

print(1 + 2)
print('1' + '2')
print([1,2] + [3,4] )
print("------此节结束------")

# 减法 - 运算符
print(4 - 22)
print("------此节结束------")

# 乘法 * 运算符
print(4 * 2)
print("------此节结束------")

# 幂 ** 运算符
print(3 ** 5) #计算3^5
print("------此节结束------")

# 除法 / 运算符
print(5 / 2)
# print(5 / 0)   # 除数不可为零。错误，ZeroDivisionError: division by zero
print("------此节结束------")

# 整除 // 运算符
print(5 // 2) # 5/2=2.5，取整为2
print("------此节结束------")

# 求模（余数） % 运算符
print(5 % 2)  # 5/2=2余1，所以值为1
print("------此节结束------")

# 复合赋值
num = 10

num += 5
print(num)
num -= 5
print(num)
num *= 5
print(num)
num /= 5
print(num)
print("------此节结束------")

# 比较运算符，输出布尔类型的值
result = 10 < 2
print(result)
result = 10 != 2 # != 不等于
print(result)
result = 10 == 10 # 判断10是否等于10
print(result)

# is 比对内存中唯一标识
a = 10    # id() 返回内存地址
print(id(a))  # 内存结果2913529102864
b = 10
print(id(b))  # 内存结果2913529102864
print(a is b) #True，并没有分配两块内存
'''
这种现象是由于 Python 的一项内存优化机制，称为整数缓存（Integer Caching）或小整数对象池（Small Integer Object Pool）。Python 解释器（特指 CPython）为了优化，会缓存一定范围内的整数对象。这个范围通常是 [-5,256]，由于 10 在这个 [-5, 256] 的缓存范围内，Python 不会为 a 和 b 分别创建新的整数对象。相反，a 和 b 都会指向内存中已经存在的、代表整数 10 的那个 预分配对象 。因此，id(a) 和 id(b) 是相同的。

简单来说，Python 会预先创建一定范围内的整数对象，并将它们存储在一个固定的内存区域。当程序中需要使用这些范围内的整数时，Python 不会重新创建新的对象，而是直接引用已经存在的对象。
 
这种机制主要有两个好处：
1.节省内存空间：对于频繁使用的小整数，避免了重复创建相同的对象，从而减少了内存占用。
2.提高性能：直接引用已存在的对象比创建新对象更快，可以提升程序的执行效率。

'''

a = [1]
print(id(a))  # 内存结果1832779915136
b = [1]
print(id(b))  # 内存结果1832747028736
print(a is b) # False，分配了两块内存
print("------此节结束------")

# 链式比较运算符
num = 10
print(5 < num < 20)  # python可以使用链式运算
print(10 < num < 20) #有一边不符合就是False
print("------此节结束------")

# 逻辑运算符 not,and,or
# not 非、取反，真-->假，假-->真
# not是一元运算符，and，or是二元运算符

c = True
print(not c) # 取反
print(bool(1)) # 1非0，输出True
print(bool(5)) # 5非0，输出True
print(not bool(1))
print("------此节结束------")

# and 与，并且，都为真才为真
print(True and False)
print(True and True)
print(0 and True) # 输出0，因为0已经是假，对于and已经判断完毕
print(1 and 3) # 输出3，只有判断完3才可知是否成立
print("------此节结束------")

# or 或，只要有一个为真则为真
print(True or False)
print(1 or False) # 输出 1
print('1' or False) # 输出1，因为字符串非空
print('' or False) # 输出False，因为字符串空
print(1 or 3) # 输出1，因为1为真，则真（又称短路运算，因为1已经是真，所以不需要后续判断）
print(0 or 3) # 输出3，因为3为真，则真
print(0 or False) # 输出False，因为需要判断到False，才可知道结果
print(0 or False or 6) # 输出6，or只需要一个为真即为真，判断到6为真，输出6
print("------此节结束------")

'''
注意：
1.非bool类型的值，如果作为真假来对比，一般是：非0即True，非空即True
2.整个逻辑表达式结果不一定只是True和False，识别到哪个表达式结果，就会把哪个表达式返回出来
'''