#数据容器入门

#思考一个问题：如果我想要在程序中，记录5名同学的信息，如姓名，该如何做呢
name_list=['王力宏','周杰伦','林俊杰','张学友','刘德华']
print(name_list)


#数据容器的目的就是批量存储和批量使用去使用多份数据

#数据容器根据特点的不同，如：
#是否可以修改
#是否支持重复元素
#是否有序
#分为5类
#分别是：列表（list），元组（tuple），字符串（str），集合（set），字典（dict）

#有一个人的姓名（TOM）怎么在程序中存储
#答：字符串变量

#基本语法
#字面量
#[元素1，元素2，元素3，元素4.....]

#定义变量
#变量名称：[元素1，元素2，元素3，元素4.....]

#定义空列表
#变量名称=[]
#变量名称=list()

#案例演示：使用[]的方式定义列表
name_list=['itheima','itcast','python']
print(name_list)
print(type(name_list))

my_list=['itheima',666,True]
print(my_list)
print(type(my_list))

#定义一个嵌套列表
my_list=[[1,2,3],[1,2,3]]
print(my_list)
print(type(my_list))


#列表的下表索引
#正向索引
#列表第一个是0，依次往后推
you_list=['tom','lily','rose']
print(you_list[0])


#反向索引
#列表最后一个是-1，依次往前推
you_list=['tom','lily','rose']
print(you_list[-2])


#如果列表是嵌套的列表，同样支持下标索引
#例如：list[1][0],表示列表1中的0号元素

first_list=[['tom','lily','rose'],['1','2','3']]

print(first_list[0][2])#取到rose



#列表的常用操作
#插入元素
#删除元素
#清空列表
#修改元素
#统计元素个数


#列表的查询功能（方法）
#功能；查找指定元素在列表的下标，如果找不到，报错ValueError
#语法；列表.index(元素)
#index就是列表对象（变量）内置的方法（函数）

#演示数据容器之；list列表的常用操作
onelist=['tom','lily','rose']

#1.1查找某元素在列表内的下标索引
index=onelist.index("tom")
print(f"tom在列表中的下标索引值是：{index}")

#1.2如果被查找的元素不存在，会报错
# index=onelist.index("hello")
# print(f"hello在列表中的下标索引值是：{index}")


#2修改特定下标索引的值
#语法：列表[下标]=值
onelist=['tom','lily','rose']
#把tom改成you
onelist[0]="you"
print(f"列表列表被修改元素值后，结果是{onelist}")

#3在指定下标位置插入新元素
#语法：列表.insert(下标，元素)，在指定的下标位置，插入指定的元素
#在onelist中插入best
onelist.insert(1,"best")
print(f"列表插入元素后的结果是{onelist}")

#4在列表的尾部追加  单个  新元素
#语法：列表.append(元素)
onelist.append("youzzz")
print(f"在尾部添加元素后的列表为{onelist}")

#5在列表尾部添加一批元素
#语法：extend（其他数据容器），将其他数据容器的内容取出，依次追加到列表尾部
onelist2=[1,2,3]
onelist.extend(onelist2)
print(f"追加后的onelist变成{onelist}")


#6元素的删除
#语法1：del关键字指定列表的下标
#语法2：列表.pop(下标)

#6.1del关键字指定列表的下标
del onelist[2]
print(f"删除元素后的列表为{onelist}")#此时的onelist为['you', 'best', 'rose', 'youzzz', 1, 2, 3]


#6.2列表.pop(下标)
element=onelist.pop(2)
print(f"通过pop方法取出元素后列表内容{onelist}，取出的元素为{element}")


#7删除元素在列表中的第一个匹配项
#语法：列表.remove(元素)
onelist=['you', 'best','youzzz',  'best',1, 2, 3]
onelist.remove("best")
print(f"通过remove方法移除元素后，列表的结果是：{onelist}")#会删掉第一个匹配的选项


#8清空列表内容
#语法：列表.clear()
onelist.clear()
print(f"列表被清空了，此时的列表是{onelist}")


#9统计某元素在列表内的数量
#语法：列表，count(元素)
onelist=['you', 'best','youzzz',  'best',1,1,1, 2, 3]
count = onelist.count(1)#可以用count去接收返回值
print(f"onelist里面的1有{count}个")


#10统计列表中的全部元素数量
#语法：len(列表)
onelist=['you', 'best','youzzz', 'best',1,1,1, 2, 3]
count = len(onelist)

print(f"列表的元素数量总共有：{count}个")




#练习案例
#有一个列表，内容是:[21,25,21,23,22,20],记录的是一批学生的年龄

#请通过列表的功能（方法），对其进行
#1.定义这个列表，并用变量接收它
#2.追加一个数字31，到列表的尾部
#3.追加一个新列表[29，33，30]，到列表的尾部
#4.取出第一个元素（应是21）
#5.取出最后一个元素（应是30）
#6.查找元素31，在列表中的下标的位置

mylist = [21,25,21,23,22,20]


mylist.append(31)
print(f"添加后的列表为{mylist}")


mylist2 = [29,33,30]
mylist.extend(mylist2)
print(f"添加列表后的列表为{mylist}")


element=mylist.pop(0)
print(f"取出后的列表为{mylist}，取出的元素为{element}")

element1 = mylist.pop(-1)
print(f"取出后的列表为{mylist}，取出的元素为{element1}")

index = mylist.index(31)
print(index)

#元组和列表的区别在于：列表可以被修改，而元组不行，元组可以看作一个只读的list
#元组的定义：定义元组用小括号，且使用逗号隔开各个数据，数据可以是不同的数据类型


#定义元组
t1 = (1,"hello",True)
t2 = ()
t3 = tuple()
print(f"t1的类型是：{type(t1)}")
print(f"t2的类型是：{type(t2)}")
print(f"t3的类型是：{type(t3)}")
#t2和t3是空元组

t4 = ("hello",)#如果一个元组的内容只有一个，在第一个后面要写一个逗号，否则数据类型是str


#元组的嵌套

t5 = ((1,2,3),(4,5,6))
print(f"t5的类型是{type(t5)}")

#下标索引去取出内容
num = t5[1][2]
print(f"num的值是：{num}")



#元组的操作：index查找方法
t6 = ("传智教育","heima","python")
index = t6.index("python")
print(f"在元组t6中查找找python的下标是：{index}")

#元组的操作：count统计方法
t7 = ("chuanzhiedu","heima","heima","heima","python")
count = t7.count("heima")
print(f"t7中统计heima一共有{count}个")

#元组的操作：len函数统计元组元素的数量
t8 = ("yoouzzz","chuanzhiedu","heima","heima","heima","python")
number = len(t8)
print(f"t8元组中的数量为{number}个")


#元组的遍历：while
index = 0
while index < len(t8):
    print(f"元组的元素有{t8[index]}")
    index += 1


#元组的遍历：for
print("-------------")
for element in t8:
    print(f"元组的元素有{element}")


#不可以修改元组的内容，否则会直接报错

#测试：修改元组，t8 = ("yoouzzz","chuanzhiedu","heima","heima","heima","python")
#t8[0]="chuanzhiedu"  会直接报错


#可以修改元组内的list的内容（修改元素、增加、删除、反转等）

#尝试修改元组的内容
t9 = (1,2,["itheima","itcast"])
t9[2][1] = 'bast'
print(t9)  #结果(1,2,['itheima','best'])




#字符串是字符的容器，一个字符串可以存放任意字符的容器

#字符串的索引
my_str = "itheima and itcast"

#通过下标索引取值
value = my_str[2]
value2 = my_str[-16]
print(f"从字符串{my_str}取下标为2的元素，值是{value}，取下标为-16的元素，值是{value2}")

#字符串是一个不可修改的字符串容器
#修改、移除、追加均不可完成

#字符串index
#语法：字符串.index()
value = my_str.index("and")
print(f"在字符串{my_str}中查找and，其起始下标为：{value}")


#字符串的替换replace

#语法：字符串.replace(字符串1，字符串2)
#功能：将字符串内的全部内容：字符串1，替换为字符串2
#注意：不是修改字符串本身，而是得到了一个新的字符串

new_my_str = my_str.replace("it","程序")
print(f"新的字符串是{new_my_str}，旧的字符串是{my_str}")
#新的变了，旧的字符串没有变


#字符串的分割
#语法:字符串.split(分隔符字符串)
#功能；按照指定的分隔符字符串，将字符串划分为多个字符串，并存入列表对象中
#注意：字符串本身不变，而是得到了一个列表对象

#split方法
my_str = "hello python itheima itcast"
my_str_list = my_str.split(" ")#根据空格分割
print(f"将字符串{my_str}进行替换后得到{my_str_list}，类型是{type(my_str_list)}")

#strip方法
my_str = "   itheima and itcast   "
new_my_str = my_str.strip()#不传入参数，去除首尾空格
print(f"字符串{my_str}进行split切分后得到：{new_my_str}")

my_str = "12itheima and itcast21"
new_my_str = my_str.strip("12")
print(f"字符串{my_str}进行split切分后得到：{new_my_str}")#去除12，其实是分成两个字符，1和2，所以12和21都被去除


#统计字符串中某字符串的出现次数，count方法
my_str = "itheima and itcast"
count = my_str.count("it")
print(f"字符串{my_str}中it出现的次数是{count}")


#统计字符串的长度，len方法
num = len(my_str)
print(f"字符串{my_str}的长度是{num}")


#字符串的特点：
#只可以存储字符串
#支持下标索引
#允许重复字符串存在
#不可以修改（增加或者删除元素等）
#支持for循环


#给定一个字符串“itheima itcast boxuegu"
#统计字符串内有多少个it字符
#统计字符串内有多少个空格，全部替换成字符"|"
#并按照"|"进行字符串分割，得到列表

#1：
testlist = "itheima itcast boxuegu"
num = testlist.count("it")
print(f"字符串{testlist}中一共有{num}个it")

#2.
#使用strip来替换空格
new_testlist = testlist.strip("|")
print(f"清除空格后变成|的新的字符串是{new_testlist}")

#3.
#使用split来对字符串进行分割
new_testlist = new_testlist.split("|")
print(f"更改后的字符串为{new_testlist}")


#数据容器(序列)的切片
#序列是指：内容连续、有序，可使用下标索引的一类数据容器
#列表、元组、字符串均可以视为序列

#切片：从一个序列中取出一个子序列
#语法：序列[起始下标：结束下表：步长]
#表示从序列中，从指定位置开始，依次取出元素，到指定位置结束，得到一个新序列：
#起始下标表示从何处开始，可以留空（表示从头开始）
#结束下标(不含)表示何处结束，可以留空（视作截取到结尾）
#步长表示依次取元素的间隔
    #步长1表示一个个取元素
    #步长2表示跳过一个元素取
    #步长N表示，每次跳过N-1元素取
    #步长为负数表示，反向取(注意：起始下标和结束下标也要反向标记)
#并不会影响序列本身，而是得到一个新的序列


#对list进行切片，从1开始，4结束，步长1
my_list = [0,1,2,3,4]
result1 = my_list[1:4:1]
print(f"结果1:切片后的list变成{result1}")

#对tuple进行切片，从头开始，到最后结束，步长为1
my_tuple = (0,1,2,3,4,5,6)
result2 = my_tuple[:]  #起始和结束表示从头到尾，步长为1可以省略
print(f"结果2:切片后的tuple变成{result2}")


#对str进行切片，从头开始，到最后结束，步长2
my_str = "01234567"
result3 = my_str[::2]
print(f"结果3:{result3}")

#对str进行切片，从头开始，到最后结束，步长-1
my_str = "01234567"
result4 = my_str[::-1]   #等同于序列反转
print(f"结果4:{result4}")

#对列表进行切片，从3开始，到1结束，步长-1
my_list = [0,1,2,3,4,5,6]
result5 = my_list[3:1:-1]
print(f"结果5:{result5}")


#对元组开始切片，从头开始，到尾结束，步长-2
my_tuple = (0,1,2,3,4,5,6)
result6 = my_tuple[::-2]
print(f"结果6:{result6}")


#案例
    #有字符串：“月薪过万，就来黑马程序员”
    #使用学过的任何方式，得到反转的字符串

my_str = "月薪过万，就来黑马程序员"
result7 = my_str[::-1]
print(f"反转后的字符串是7:{result7}")



#数据容器：set（集合）
#1.集合的定义格式
#2.集合的特点
#3.集合的常见操作


#为什么要集合
#通过特性来分析：
    #列表可以修改、支持重复操作
    #元组、字符串不可修改、支持重复元素且有序
#局限就在于他们支持重复元素
#如果场景需要对内容进行去重处理，列表、元组、字符串内就不方便了
#而集合最主要的特点就是:不支持数据重复（自带去重功能），而且内容无序

#列表使用：   []
#元组使用：   ()
#字符串使用:  ""
#集合使用:    {}


#定义集合
my_set = {"船只教育","黑马程序员","itheima","船只教育","黑马程序员","itheima","船只教育","黑马程序员","itheima"}
my_set_empty = set()     #定义空集合
print(f"my_set的内容是:{my_set},类型是:{type(my_set)}")    #打印出来后自动去重，而且会乱序
print(f"my_set_empty的内容是:{my_set_empty},类型是:{type(my_set_empty)}")

#首先：因为集合是无序的，所以集合不支持：下标索引访问
#但是集合和列表一样是允许修改的


#添加新元素
my_set.add("python")
print(f"my_set添加python后的结果是：{my_set}")

#移除元素
#语法:集合.remove(元素)，将指定元素，从集合内移除
my_set.remove("python")
print(f"my_set移除python后的结果是：{my_set}")

#随机取出一个元素
#语法：集合.pop(),功能，从集合中随机取出一个元素
#结果：会得到一个元素的结果，同时集合本身被修改，元素被移除
my_set.pop()
print(my_set)


#清空集合
my_set.clear()
print(f"集合被清空了，结果是{my_set}")


#取两个集合的差集
#语法：集合1.difference(集合2)，功能：取出集合1和集合2的差集(集合1有而集合2没有的)
#结果：得到一个新集合，集合1和集合2不变
set1 = {1,2,3}
set2 = {1,5,6}
set3 = set1.difference(set2)   #表示的是set1有而set2没有的
print(f"两个集合的差集是{set3}")
print(f"取差集后set1为{set1}，set2为{set2}")


#消除两个集合的差集
#语法：集合1.difference_update(集合2)
#功能：对比集合1和集合2，在集合1内，删除和集合2相同的元素
#结果：集合1被修改，集合2不变
set1 = {1,2,3}
set2 = {1,5,6}
set1.difference_update(set2)
print(f"消除差集后，集合1的结果；{set1}")
print(f"消除差集后，集合2的结果；{set2}")


#两个集合合并
#语法：集合1.union(集合2)
#功能：将集合1和集合2组合成新集合
#结果：得到新集合，集合1和集合2不变
set1 = {1,2,3}
set2 = {1,5,6}
set3 = set1.union(set2)
print(f"set3的结果时{set3}")



#统计集合数量
#语法：len函数
set3 = {1,2,3,5,6}
num = len(set3)
print(f"set3的长度为{num}")


#集合的遍历
#集合不支持下标索引，所以不支持while循环，但是支持for循环
for element in set3:
    print(f"集合set1的元素有：{element}")




#练习
#有如下列表对象：
#my_list = ['黑马程序员','船只博客','黑马程序员','船只博客','itheima','itcast','itheima','itcast','best']
#请：
    #定义一个空集合
    #通过for循环循环遍历列表
    #在for循环中将列表的元素加至集合
    #最终得到元素去重后的集合对象，并打印输出
my_list = ['黑马程序员','船只博客','黑马程序员','船只博客','itheima','itcast','itheima','itcast','best']
#定义一个空集合
my_set8 = set()

#通过for循环遍历列表
for element in my_list:
    #在for循环中将得到列表的元素添加至集合
    my_set8.add(element)

# 最终得到元素去重后的集合对象，并打印输出
print(f"列表的内容时：{my_set8}")
print(f"通过for循环后；得到的集合对象时：{my_set8}")



#数据容器:字典

#字典的定义:同样使用{}，不过存储的元素是一个个的：键值对
#字典的语法：
    #定义字典字面量
        # {key:value,key:value,......,key:value}     #每个key:value都是一个键值对
    #定义字典变量
        # my_dict = {key:value,key:value,......,key:value}
    #定义空字典
        # my_dict = {}          #空字典定义方式1
        # my_dict = dict()      #空字典定义方式2


#定义字典
my_dict = {"mr.wang":99,"jay chou":88,"lin":77}

#定义空字典
my_dict2 = {}
my_dict3 = dict()

print(f"字典1是{my_dict}，字典2是{my_dict2}，字典3是{my_dict3}，他们的类型是{type(my_dict)}")


#定义重复key的字典
#不允许出现重复的key，新的key会把老的key给覆盖


#字典同集合一样，不可以使用下标索引，但是字典可以通过key值来取得对应的value
my_dict = {"mr.wang":99,"jay chou":88,"lin":77}
#取到key对应的value的方法：
print(my_dict["mr.wang"])   #结果：99
print(my_dict["jay chou"])   #结果：88
#也可以定义一个变量获取值
score = my_dict["lin"]
print(f"lin的考试分数是{score}")


#字典的嵌套
#字典的key和value可以是任意数据类型（key不可以为字典，但是value没有限制）
#类型不受限制表示字典可以嵌套

#案例:mr.wang的语文是77，数学是66，英语是33，要求用字典来记录mr.wang的成绩
stu_score_dict = {
    "mr.wang":{
        "语文":77,
        "数学":66,
        "英语":33
    }
}
score = stu_score_dict["mr.wang"]["语文"]
print(f"mr.wang's Chinese score:{score}")




#字典的常用操作

#新增元素
#语法：字典[key] = value，结果：字典被修改，新增了元素
#更新元素
#语法：字典[key] = value，结果：字典被修改，新增了元素

#区别：如果key在字典中已经存在，则会更新元素，如果不存在则会新增元素



#删除元素
#语法：字典.pop(key),结果：获得指定的key的value，同时字典被修改，指定key的数据被删除
my_dict = {"mr.wang":99,"jay chou":88,"lin":77}
score = my_dict.pop("mr.wang")
print(my_dict)


#清空字典
#语法：字典.clear()
my_dict = {"mr.wang":99,"jay chou":88,"lin":77}
my_dict.clear()
print(f"字典被清空了，内容是{my_dict}")


#获取全部的key
#语法：字典.keys(),结果：得到字典中全部的key
my_dict = {"mr.wang":99,"jay chou":88,"lin":77}
keys = my_dict.keys()
print(f"字典的全部keys是：{keys}")

#遍历字典
#方式1：通过获得全部key来完成遍历
for key in keys:
    print(f"字典的全部key是{keys}")
    print()

#方式2：直接对字典进行for循环，每一次循环都是直接得到key
for key in my_dict:
    print(f"2字典的key是：{key}")
    print(f"2字典的value是：{my_dict[key]}")


#统计字典内的元素数量：len()函数
num = len(my_dict)
print(f"字典内有{num}个")




#案例：升职加薪
# 有如下员工信息，请使用字典完成数据的记录
# 并通过for循环，对所有级别为1级的员工，级别上升一级，薪水增加1000元
#  姓名  部门  工资  级别
# 王力宏 科技  3000  1
# 周杰伦 市场  5000  2
# 林俊杰 市场  7000  3
# 张学友 科技  4000  1
# 刘德华 市场  6000  2

#使用字典保存上面的数据：
money_dict = {
  "王力宏":{
      "部门":"科技",
      "工资":3000,
      "级别":1
  },

    "周杰伦":{
          "部门":"市场",
          "工资":5000,
          "级别":2
    },

    "林俊杰":{
          "部门":"市场",
          "工资":7000,
          "级别":3
    },

    "张学友":{
        "部门":"科技",
        "工资":4000,
        "级别":1
    },

    "刘德华":{
        "部门":"市场",
        "工资":6000,
        "级别":1
    }

}

# for循环遍历字典
for name in money_dict:
    # if条件判断符合条件员工
    if money_dict[name]["级别"] == 1:

        # 升职加薪操作
        # 获取到员工的信息的信息字典
        employee_money_dict = money_dict[name]
        #修改员工的信息
        employee_money_dict["级别"] = 2   #级别+1
        key = employee_money_dict["工资"] + 1000   #工资+1000
        #将员工的信息更新回money_dict
        money_dict[name] = employee_money_dict

# 输出结果
print(f"对员工进行升级加薪后的结果是{money_dict}")


#是否支持下标索引
    #支持：列表、元组、字符串 - 序列类型
    #不支持：集合、字典 - 非序列类型
#是否支持重复元素
    #支持：列表、元组、字符串 - 序列类型
    #不支持；集合、字典 - 非序列类型
#是否支持修改
    #支持:列表、集合、字典
    #不支持；元组、字符串










#数据容器通用操作 - 遍历
    #首先在遍历上
        #5类数据容器都支持for循环遍历
        #列表、元组、字符串支持while循环，集合、字典不支持(无法下标索引)

#len函数、max函数、min函数


