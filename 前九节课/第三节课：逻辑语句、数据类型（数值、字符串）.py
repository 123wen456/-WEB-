'''
循环语句：
1、for
for 自定义的变量 in 数组类型的变量：
    循环体的代码

range([开始值=0，]结束值[，步长=1]) 生成指定长度的列表类型的数据，

range(1,10,2)

1-100 偶数 range(2,101,2)

for i in [1,2,3,4]:


2、while
while 条件:
    循环体代码

while 循环的循环体内要有对条件进行限制表达式

写死循环


数值型：
1、整型 int
2、浮点型：float
3、布尔类型 True False

while True:
    死循环

控制语句：
break
continue
pass 占位


判断：
if 条件 :
    判断体代码
else:
    判断体代码
elif 条件：
    判断体代码
'''
# 引入一个随机库
import random
# 猜数字的游戏

'''
在指定的数字区间取内随机取数，
random.randint(开始值，结束值) 包含开始值和结束值
'''

sysnum = random.randint(1,10)

life = 6

print('游戏开始，系统在1-10取个数')

# 定义一个死循环
while True:
    # 获取用户的输入值，需要转成int
    num = int(input('请输入您要猜的数：'))

    # 游戏开始，生命值减1
    life = life-1

    if num > sysnum:
        print('猜大了')
        print('剩余生命值：',life)

    if num < sysnum:
        print('猜小了')
        print('剩余生命值：', life)

    if num == sysnum:
        print('猜对了，系统的数字是：', sysnum)
        break

    if life==0:
        print('机会用完，游戏结')