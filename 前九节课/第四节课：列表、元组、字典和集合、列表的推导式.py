'''
数据类型：
1、数值：整数、浮点型
2、字符串
3、列表：
格式：[值，值，值] 值类型不限制
4、元组：
5、字典：
6、集合：
'''

# list = [1,2,4,5,6,'a','b','c',[1,2,3]] 值类型不限制

# for i in range(10): [0-9]

list = list(range(20))
# print(list)

# 列表取值：索引 从0开始
# 向列表的尾部添加值
# append() 向列表的尾部添加数据
# list.append(10)
# print(list)
# exend() 向列表的尾部添加一个值（可以列表或其他类型数据）
# list.append([2,3,4])
# print(list)
# list.extend([2,3,4])
# #exend() 将可以迭达（循环遍历）的对象里面的第一个元素，逐个加入到指定列表。
# print(list)

#插入
# insert(索引,要插入的值)
# list.insert(1,'a')
# print(list)

# 删除

# remove(列表中存在的值) 删除列表中第一个符合条件的值的元素
# list.extend([2,3,2,5])
# print(list)
# list.remove(2)
# print(list)
# list.remove(2)
# print(list)

# # pop(索引)
# list.pop(1)
# print(list)
# # pop() 不指定索引的情况，默认删除最后一个
# list.pop()
# print(list)

# del list[索引]
# del list[1]
# print(list)
# # del 可以删除列表变量
# del list
# print(list)

#clear() 清空列表的值，列表变量仍然存在
# list.clear()
# print(list)

'''
切片法：通过切片表示法通过索引用来从列表中获取指定量的数据
格式：list[开始索引值:结束索引值(不包含):步长（默认值是1）] 表示从指定的【开始索引值】到【结束索引值-1】，每隔【步长】个数进获取、
开始索引、结束索引、步长都取负数
'''
print(list)
print(list[1:5]) #从第二个开始取，取索引值4
print(list[2:])  #从第三个开始取，取到最后
print(list[:5]) #从开始取到索引4
print(list[2:15:2])
print(list[::2])
#负值
print(list[-5:]) # 开始索引可以取负值，最大值是-1
print(list[-5:-3]) # 结束值索引无论正负都取不到
print(list[-5:-10:-1]) # 当三个值都为负值，相当于倒序
print(list[-1::-1]) # 当步长为负值的时候，属于倒序