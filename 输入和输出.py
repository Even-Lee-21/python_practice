# python 3.x 已经合并了raw_input 和 input
# input() 函数将接受到的内容直接当成 字符串 来运行！
# print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)
content = input("请输入内容：")  #无论输入什么，都是Str类型
print(type(content))
print(content)
print("------此节结束------")

# 以下均为 python 3.x 的输出，
# 包括输出一个值，输出一个变量，输出多个变量，格式化输出，输出到文件中，输出不自动换行，输出的各个数据使用分隔符分割

print(123)
num = 55
print(num)  # 输出一个变量
print("------此节结束------")

num2 = 44
print(num,num2) # 输出多个变量
print("------此节结束------")

name = 'sc' # 格式化输出
age = 18
print("我的名字是%s，年龄是%d"%(name,age))# Python 早期版本中主要的字符串格式化方法，借鉴了 C 语言printf 函数的风格,对于需要显式指定类型占位符，如 %s (字符串)、%d (整数)、%f (浮点数) 等。如果类型不匹配，可能会引发 TypeError。特点：可读性差，灵活性低
print("我的名字是{0}，年龄是{1:d}".format(name,age)) # str.format()方法，通常不需要显式指定类型，它会自动转换。但也可以通过在花括号内添加格式说明符来控制，例如 "{:d}"。
print(f'我的名字是{name}，年龄是{age}') # python 3.6以上可以直接使用此f-strings (格式化字符串字面量),是目前最现代且推荐的字符串格式化方法，可读性: 极高。变量直接嵌入到字符串中，使得代码非常直观易懂，一眼就能看出变量与输出字符串的对应关系。通常情况下，f-strings 是这三种方法中性能最高的，因为它们在编译时会被转换为更高效的字节码。支持在花括号内直接执行表达式，例如 f"result is {x + y}" 或 f"name is {user.name.upper()}"，这极大地增强了其表达能力。
print("------此节结束------")

f = open('test.txt',"w") # 打开一个名为 test.txt 的文件，并准备以“写入”模式进行操作.当以写入模式打开文件时：
# 如果 test.txt 文件 不存在 ：Python 会自动创建一个新的名为 test.txt 的空文件。
# 如果 test.txt 文件 已存在 ：Python 会清空该文件已有的所有内容，然后你才能开始写入新的内容。
# 这一点非常重要，因为原有的数据会丢失。使用完文件后，务必调用 f.close() 来关闭文件，以确保所有写入操作都已刷新到磁盘并且释放系统资源。
# ！！重要提示：以 "w" 模式打开文件时，如果文件已存在，其原始内容会被覆盖且无法恢复。如果意图是在文件末尾追加内容而不是覆盖，应该使用 "a" (append mode) 模式。
print("xxxxx1",file=f)
f.close()
print("------此节结束------")
'''
更推荐的做法是使用 with open(...) as f: 语句，它能自动管理文件的关闭
name = 'sc'
age = 18

with open('test.txt', 'w') as f:
    # 在 'with' 代码块内部， 'test.txt' 是打开的，并且可以通过变量 'f' 来操作,'w' 模式意味着：如果文件不存在，则创建它；如果文件存在，则清空其内容
    f.write(f"我的名字是{name}。\n")  # 使用 f-string 写入第一行，并添加换行符 \n
    f.write(f"我的年龄是{age}岁。\n") # 写入第二行
# 当代码执行到这里时 (即跳出 'with' 语句块)，'test.txt' 文件已经被自动关闭了。不需要再写 f.close()。
print("'test.txt' 文件已写入并自动关闭。")
'''
print('abcd') # print() 函数的 end 参数默认值是换行符 '\n'
print('abcd',end="\n") # 输出后，end 参数默认以换行符结尾,作用是：在打印完所有 objects (传递给 print 的参数) 之后，追加在输出末尾的字符串。
print('abcd',end="lol") # 输出后，以 lol 结尾，且光标不换行，后续接着 lol 输出
print('abcd',end="")  #输出后，光标不换行，不加任何字符
print("------此节结束------")

