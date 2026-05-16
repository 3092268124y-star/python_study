#for循环
# from http.cookiejar import offset_from_tz_string

#遍历字符串

#定义字符串name
name="itheima"

#for循环处理字符串
for x in name:
    #将name的内容挨个取出赋予x临时变量
    #就可以在循环体内对x进行处理
    print(x)

#for 变量 in 被处理的数据
#同while循环不同，for循环是无法定义循环条件的
#只能从被处理的数据集中，一次去除内容进行处理
#理论上来讲python的for循环无法构建无限循环（被处理的数据集不可能无限大）

#练习案例：数一数有几个a
# 定义字符串变量name，内容为“itheima is a brand of itcast”
# 通过for循环，比哪里此字符串，统计有多少个字符”a“
#计数可以i在循环外定义一个整数类型变量用来做累加计数
#判断是否为字母“a”，可以通过if语句结合比较运算符来完成

name="itheima is a brand of itcast"
#定义一个变量，用来统计有多少个a
count=0
#for循环
#for 循环变量 in 被统计的数据
for x in name:
    if x=="a":
        count+=1

print(f"被统计的字符串有{count}个a")

# range语句

#for 临时变量 in 待处理数据集
#循环满足条件时执行的代码
#语法中的待处理数据集，严格来说称之为序列类型
#for循环语句本质上是遍历：序列类型

#range语法1
#获取一个从0开始，从num结束的数字序列（不含num本身）
for x in range(10):
    print(x)

#range语法2
for x in range(2,9):#从2到9，但是不包括9
    print(x)

#range语法3
#range（num1,num2,step）
for x in range(1,20,2):#1到20，步伐为2
    print(x)


#定义一个数字变量num，使用range语句，获取从1到num的序列，使用for循环遍历它
#在遍历过程中，统计有多少偶数出现
count=0
for x in range(1,20050209):
    if x%2==0:
        count+=1

print(f"1到20050209一共有{count}个偶数")



#变量作用域
for i in range(5):
    print(i)

print(i)#可以访问i变量，但是不规范

#规范写法
i=0
for i in range(5):
    print(i)
print(i)



#for循环的嵌套应用
#坚持跑步100天
#每天跑10圈
i=1
for i in range(1,101):
    print(f"今天是跑步的{i}天")
    for x in range(1,11):
        print(f"今天跑了{x}圈")
print("锻炼成功")


#for循环打印九九乘法表

for i in range(1,10):#行
    for x in range(1,i+1):#列
        print(f"{i}*{x}={i*x}\t",end="")

    #外层循环可以通过print输出一个回车符
    print()



#break语句和continue语句


#continue关键字用于中断本次循环直接进入下一次循环，可以用于for循环和while虚幻，效果一致
#eg:
for i in range(1,6):
    print("语句1")
    continue
    print("语句2")
#可以看到print("语句2")变成灰色，所以语句2不会被执行，只针对内层循环，无法影响外层循环


#break关键字用于直接结束循环
#也就是直接跳出内层循环

for i in range(1,6):
    print("语句1")
    break
    print("语句2")
print("语句3")




#综合案例
#员工编号从1到20，从编号1开始，一次领取工资，每人可领1000元
#领工资时，财务判断员工的绩效分（1~10），（随机生成），如果低于5，不发工资，换下一位
#如果工资发完了，结束发工资

sum=10000
for i in range(1,21):
    #随机数生成
    import random
    num=random.randint(1,10)
    print(f"员工{i}号，你的绩效分是{num}")
    if sum>0:

        if num>=5:
            sum-=1000
            print(f"员工{i}，你获得了1000元工资")

        else:
            print("绩效不达标，没有工资")
    else:
        print("没钱了不发了")
