'''
python的语法

语
1、没有结束符，一行只能写一个表达式
2、同级代码要左端对齐
3、变量定义自由，对类型没有严格限制

注释：
1、单行：# 快捷键ctrl+/
2、多行：'''  '''   """  """

输出：
print(‘要输出的内容’,end="\n") 默认独占一行，end=只对当前print()
print(‘要输出的内容’，‘要输出的内容’，‘要输出的内容’，‘要输出的内容’)

变量的作用域：由外向内

运算符：
加 减 乘 除 整除 取余 绝对值 幂

整除：// 5//3=1    
取余：%  5%3=2
幂： **  5*2  5**2

取一个百位数，个位+十位+百位==10

100-1000

个位：个位%10
十位：十位//10%10
百位：百位//100%10

逻辑运算符：
与：and
或：or
否定 not 

输入:input('提示词') 默认的类型是字符串类型

类型转换：
int(）
float()
str()

'''
# a = int( input('请输入一个数：') )
# b = int(input('请输入一个数：'))
#
# c = a+b
# print('a+b=',c)

# 变量赋值 默认是支持分号为结束符，但不建议这么用
# a = 1; b = 2;
# print(a,b)
#用逗号对变量进行同时赋值
# a,b =1,2
# print(a)
# print(b)

# split() 分割函数
# a,b = input("请输入一个值，用空隔开").split(' ')

# map(int,input().split())
# a,b = map(int,input("请输入一个值，用空隔开:").split(' '))
# c = a + b
# print(c)

#字符串拼接,输出格式，输出格式化
#用+或者,号，用逗号输出中间会出现空格
# a = 'hello'
# b = 'world'
# print(a+b)
# print(a,b)
# # 输出格式化
# print('ni hao %s %s'%(a,b))
# print('ni hao {} {}'.format(a,b))
# print(f'ni hao {a} {b}')

# for i in range(100,1001):
#     a = i%10
#     b = i//10%10
#     c = i//100%10
#     if a+b+c==10:
#         print(i)

text='中 华 人 民 共 和 国'.split(' ')
print(text)
for i in text:
    print(i)

# text = '中,华,人,民,共,和,国'.split(',')
# print(text)
