#布尔类型用于表示真和假
#布尔类型：true和false

# result=10>5
# print(f"10>5的结果是{result}，类型是{type(result)}")
#
# result="itheima"=="you"
# print(f"字符串itheima和you是否相等{result}，类型是{type(result)}")
#
# num1=10
# num2=15
# print(f"10>15的结果是{num1>num2}")#除了可以定义比较运算，还可以通过比较计算得到布尔类型



#if语句的基本格式

age=20
if age>=18:#注意要有冒号
    print("我已经成年了")


#if和else

age=int(input("请输入你的年龄"))
if age>=18:
    print("您已成年，游玩需要补票10元")
else:
    print("您未成年，可以免费游玩")


# if elif else语句
print("欢饮来到黑马")
height=int(input("请输入你的身高"))
vip_level=int(input("请输入你的vip级别"))
day=int(input("输入今天的日期"))
if height < 120:
    print("您的身高小于120，可以免费游玩")
elif vip_level >3:
    print("您的vip级别大于3，可以免费游玩")
elif day==1:
    print("今天1号，可以免费")
else:
    print("不好意思，所有条件都不满足，需要购票，祝您游玩愉快")


# 满足1将不会理会2和3
# 满足2将不会理会3
# 123都不满足，进入else
# else也可以不屑，效果等同于3个独立的if判断

print("欢迎来到黑马")

if int(input("请输入你的身高"))< 120:
    print("身高小于120，可以免费")
elif int(input("请输入你的vip级别"))>3:
    print("vip级别大于3，可以免费")
elif int(input("输入今天的日期"))==1:
    print("今天日期是1号，可以免费")
else:
    print("不好意思，所有条件都不满足，需要购票，祝您游玩愉快")

# elif可以写多个
# 判断是互斥且有序的，上一个满足了后面的就不会满足了
# 可以在条件判断中，直接写input语句，节省代码量


# 练习案例

# 练习案例：猜猜心里数字
# 1.定义一个变量，数字类型，内容随意。
# 2.基于input语句输入猜想的数字，通过if和多次elif的组合，判
# 判断猜想数字是否和心里数字一致。
number=29
if int(input("请输入第一次想的数字"))==29:
    print("恭喜你猜对了")
elif int(input("不对，再猜一次"))==29:
    print("恭喜你猜对了")
elif int(input("不对，再猜最后一次"))==29:
    print("恭喜你猜对了")
else:
    print("全猜错了，是29")


#判断语句的嵌套
print("欢迎来到南昌大学")
if int(input("请输入你的升高"))>120:
    print("大于120，不能游玩")
    print("如果你的vip等级大于3，可以游玩")

    if int(input("请输入你的VIP等级"))>=3:
        print("可以免费")
    else:
        print("需要补票10元")
else:
    print("欢迎你小朋友")





# 自由组合嵌套，需求如下
# 公司要发礼物，条件是：
# 必须是大于等于18岁小于30的
# 同时入职时间需要满足大于两年，或者级别大于3才可以领取
if (age := int(input("请输入你的年龄："))) >= 18:#“ :=  被称为海象运算符， 把转换后的整数赋值给变量名age ”
    print("成年人符合，继续判断")


    if age <= 30 :
        print("年龄达标，继续判断")


        if int(input("请输入你的入职年龄"))>2:
            print("恭喜你可以领取")
        else:
            print("入职年龄不符合，继续判断")

            if int(input("请输入你的级别"))>=3:
                    print("级别很高，可以领取")
            else:
                print("级别不够")
    else:
        print("你太老了")

else:
    print("年龄不符合")







# # 1. 修正海象运算符括号：确保 age 拿到的是转换后的整数
# if (age := int(input("请输入你的年龄："))) >= 18:
#     print("年龄下限符合，继续判断...")
#
#     # 2. 修正逻辑嵌套：只有在 18-30 岁之间，才去问入职时间和级别
#     if age < 30:
#         print("年龄上限达标，继续判断...")
#
#         # 3. 判断入职时间
#         if int(input("请输入你的入职年限：")) > 2:
#             print("恭喜你，入职超过2年，可以领取！")
#         else:
#             print("入职年限不符合，尝试判断级别...")
#
#             # 4. 判断级别
#             if int(input("请输入你的级别：")) > 3:
#                 print("级别达标，可以领取！")
#             else:
#                 print("很遗憾，级别也不够，无法领取。")
#     else:
#         print("你超过30岁了，不符合领取条件。")
#
# else:
#     print("年龄小于18岁，不符合要求。")







#案例需求：
    # 定义一个1~10的数字，随机产生，通过3次判断来猜出数字

#案例要求
    # 1.数字随机产生，范围1~10
    # 2.有3次机会猜测数字，通过3层嵌套判断实现
    # 3.每次猜不中，会提示打了或者小了

    # 可以通过如下代码定义一个变量num，变量内存储随机数字
    # import random
    # num=random.randint(1,10)

# 案例需求：
# 定义一个1~10的数字，随机产生，通过3次判断来猜出数字

# 案例要求
# 1.数字随机产生，范围1~10
# 2.有3次机会猜测数字，通过3层嵌套判断实现
# 3.每次猜不中，会提示打了或者小了

# 可以通过如下代码定义一个变量num，变量内存储随机数字
# import random
# num=random.randint(1,10)

import random

num = random.randint(1, 10)
guess_num = int(input("请输入你猜的数字"))

if guess_num == num:
    print("恭喜你猜对了")
else:
    print("猜错了")

    if guess_num > num:
        print("猜大了")
    else:
        print("猜小了")

    guess_num = int(input("请再猜第二个"))

    if guess_num == num:
        print("恭喜你猜对了")

    else:
        print("猜错了")

        if guess_num > num:
            print("猜大了")
        else:
            print("猜小了")

        guess_num = int(input("请再猜第三个"))

        if guess_num == num:
            print("恭喜你猜对了")

        else:
            print("猜错了")

            if guess_num > num:
                print("猜大了")
            else:
                print("猜小了")

                print(f"数字是{num}")













