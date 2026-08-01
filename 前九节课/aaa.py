# a = 1
# b = 2
# print(a==b)
# print(a>b)
# a = int(input("请输入一个数:"))
# b = int(input("请输入一个数:"))
# print(a+b)

# a = 1;b = 2;
# print(a+b)


import random
symnum = random.randint(1,10)
life = 5
print('游戏开始,请输入你的数')
while True:
    num = int(input('请输入你的数:'))
    if num>symnum:
        print('猜大了')
        life=life-1
        print("当前生命值:",life)
    if num<symnum:
        print('猜小了')
        life = life - 1
        print("当前生命值:", life)
    if num==symnum:
        print('正确')
        break
    if life==0:
        print('机会用完，游戏结')
