"""
D2 · 列表与切片（关卡，对应计划 P13～P26）

知识点：
  - 列表创建、增删改查：append / insert / remove / pop / sort / reverse
  - 索引与负索引：lst[0] 是第一个，lst[-1] 是最后一个
  - 切片 lst[start:stop:step]，左闭右开（stop 取不到）
  - 特殊切片：lst[::-1] 反转，lst[::2] 隔一个取一个
  - 列表推导式：[表达式 for 变量 in 可迭代对象]
  - 浅拷贝 vs 深拷贝：copy.copy / copy.deepcopy，以及赋值只是引用

关卡要求（先口算再运行，全对才算过）：
  给 5 个列表，先在纸上写出每个切片的结果，再运行核对。
  必做切片：[::-1]、[-2:]、[1:4]、[:2]、[::2]、[-3:-1]

最关键的一课 —— 引用语义：
  a = b 只是「两个名字指向同一个对象」，不是复制。
  改 a 里的内容，b 也会变；这跟 C# 的值类型直觉相反，务必用 Python Tutor 跑一遍。

提示（API 关键词）：
  lst.append(x) / lst.insert(i, x) / lst.pop(i) / lst.remove(x)
  lst.index(x) / lst.count(x) / len(lst)
  sorted(lst) / lst.sort(key=lambda x: ...)
  [x for x in lst] / [x * 2 for x in lst if x > 0]
  copy.deepcopy(lst)

TODO:
  1. 建 5 个测试列表
  2. 对每个列表，把上面 6 种切片的「预期结果」先写成注释
  3. 运行核对，把实际结果打印出来
  4. 用列表推导式生成「每个元素的平方」
  5. 演示一次浅拷贝与深拷贝的差异（改副本，看原对象动不动）


笔记：
  1.列表可以容纳不同类型的数据
  2.最后一个元素的下标索引值可以是-1，倒数第二个是-2，以此类推
"""

# TODO: 在下面写你的代码

import copy

rhyme = [1, 2, 3, 4, 5, "上山打老虎"]
for each in rhyme:
    print(each)
length = len(rhyme)
print(length)
print(rhyme[0:3])

Test1 = [1, 2, 3, 4, 5]
Test2 = [11, 22, 33, 44, 55]
Test3 = ["A", "b", "C", "D", "e"]
Test4 = ["胡曼", "奇奇", "胡曼宝宝", "奇奇妈妈", "大王"]
Test5 = [10, 20, 30, 40, 50]

Test1.append(20)
print(Test1)
# 6种切片
print(Test2[::-1])  # 反转列表
print(Test3[-2::])  # 取最后两个?
print(Test4[1:4])  # 为什么是3个，取下标 1、2、3，不含 4
print(Test5[:2])  # 取前两个
print(
    Test1[-3:-1]
)  # 啥意思， 负索引从右往左数：-1 是最后一个（20），-2 是 5，-3 是 4，再套左闭右开：取 -3 和 -2 两个位置，不含 -1 → 实际结果 [4, 5]
print(Test5[::2])  # 间隔一个来取

result = []
for x in Test1:
    result.append(pow(x, 2))
print(result)
print("长度是:" + str(len(Test4)))

result1 = [
    pow(x, 2) for x in Test1
]  # 两者是同一个思路：「对每个元素做点什么、收集起来」不写显式循环，一行表达。C# 里 Select / Where 用得多熟，Python 里推导式就用得多常见。
print(result1)

# Test6 = [[1, 2, 3], [4, 5], 6]
# b = Test6
# c = copy.copy(Test6)
# d = copy.deepcopy(Test6)
# print(b, c, d)

# TODO 5：浅拷贝 vs 深拷贝（替换 80-83 行）
a = [[1, 2], [3, 4]]  # 原对象：必须嵌套，内层是列表
b = a  # 别名：两个名字指向同一个对象
c = copy.copy(a)  # 浅拷贝：只复制外层
d = copy.deepcopy(a)  # 深拷贝：里里外外都复制

# 关键动作：改每个副本的「内层」
b[0][0] = "改了b"
c[0][0] = "改了c"
d[0][0] = "改了d"

# 看原对象 a 跟着谁动了
print("a =", a)
print("b =", b)
print("c =", c)
print("d =", d)


# 笔记
heros = ["蜘蛛侠", "绿巨人", "钢铁侠", "黑寡妇", "鹰眼", "雷神", "美队"]
heros[3:] = ["武松", "林冲", "李逵"]  # 替换后三个还是从第三个开始替换
print(heros)

nums = [1, 9, 34, 4, 6, 23, 2, 99]
print(
    nums.sort()
)  # sort() 是「原地排序」，它直接把 nums 本身排好，不返回任何东西——返回值是 None。所以 print(nums.sort()) 打印的是 None，而不是排序结果
nums.sort()
print(nums)
nums.reverse()  # 原地反转,不是从大到小
print(nums)

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for i in matrix:
    for each in i:
        print(each)
for i in matrix:
    for each in i:
        print(each, end=" ")
    print()

# 深拷贝浅拷贝
x = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
y = copy.copy(x)
z = copy.deepcopy(x)
x[0][0] = 0
print(y)  # [[0, 2, 3], [4, 5, 6], [7, 8, 9]]
print(z)  # [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 列表推导式

oho =[1,2,3,4,5]
for i in range(len(oho)):
    oho[i]=oho[i]*2
print(oho)

oho= [i *2 for i in oho]
print(oho)

x=[i+1 for i in range(10)]
print(x)