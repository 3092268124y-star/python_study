#组织好的，可以重复使用的，用来实现特定功能的代码段
from ctypes import HRESULT

from unicodedata import lookup

#需求，统计字符串的长度，不适用内置函数len()

str1="itheima"
str2="itcast"
str3="python"

count=0
for i in str1:
    count+=1
print(f"itheima的长度是{count}")

#使用函数
#def 函数名(传入参数):
    #函数体
    #return 返回值
def my_len(data):
    count = 0
    for i in data:
        count+=1
    print(f"字符串{data}的长度是{count}")




def say_hi():
    print("hi")

say_hi()#括号里也可以没有东西

#自助查核酸

def test_hesuan():
    print("请检查核酸")


test_hesuan()


#传入参数
def add(x,y):
    sum = x + y
    print(f"{x}+{y}的结果是{sum}")

add(1000,2000)


#练习
#定义一个函数，名称任意，并接受一个参数参入（数字类型，表示体温）
#在函数内进行体温判断（正常范围：小于等于37.5度），并输出以下内容
#您的体温是37，3度，体温正常
#您的体温是39.3度，需要隔离


def tmp(x):
    print(f"您的体温是{x}")
    if x<=37.5:
        print("您的体温正常")
    else:
        print("您需要隔离")



#函数返回值

#函数值返回后可以用变量取接收它

def add(x,y):
    sum=x+y
    return sum

r=add(100,200)
print(r)

#return后面的所有代码都不执行

#return默认返回none函数

def say_hi():
    print("你好")
    return None


result=say_hi()
print(f"无返回值函数，返回结果是{result}")
print(f"无返回值函数，返回内容类型是{type(result)}")


def chack_age(age):
    if age>=18:
        return"success"
    else:
        return None

result=chack_age(16)
if not result:
    #进入if表示result是none值  也就是false
    print("未成年，不可以进入")

#none取定义无初始内容的变量

#name=None



#函数是纯代码语言，想要理解其含义，就需要一行行去阅读理解代码，效率比较低
#我们可以给函数添加说明文档，辅助理解函数的作用

def add(x,y):
    """
    add函数可以接收两个参数，进行两数参加的功能
    :param x:形参x表示相加的其中一个数字
    :param y:形参y表示相加的另一个数字
    :return:返回值是2数相加的结果
    """

    result = x + y
    print(f"两数相加的结果是{result}")
    return result


add(5,6)





#函数的嵌套调用：指的是一个函数里面又调用了另外一个函数

#定义函数func_b
def func_b():
    print("---1---")

def func_a():
    print("---2---")

    func_b()

    print("---3---")

func_a()


#global关键字：可以修改全局变量的值

num=200

def test_a():
    print(f"test_a:{num}")

def test_b():
    num=500
    print(f"test_b:{num}")


test_a()
test_b()

print(f"num的值是{num}")



print("------更新-----")

num=200

def test_a():
    print(f"test_a:{num}")

def test_b():
    global num
    num=500
    print(f"test_b:{num}")


test_a()
test_b()

print(f"num的值是{num}")


#案例：黑马ATM

#定义一个全局变量：money，用来记录银行卡余额，默认5000000
#定义一个全局变量：name，用来记录客户姓名（启动程序时输入）
#定义如下函数：查询余额函数，存款函数，取款函数，主菜单函数
#要求：
#程序启动后要求输入客户姓名
#查询余额、存款、取款后都会返回主菜单
#存款取款后都应显示一下当前余额
#客户选择退出或者输入错误，程序会退出，否则一直运行

money=5000000
name=input("请输入您的姓名：")
addmoney=None


#查询余额
def look_my_money():
    print("--------查询余额----------")
    print(f"您好{name}，您的余额为{money}")
#存款
def add_my_money():
    print("-------存款------------")
    global money
    addmoney=input("请输入您要存的金额")
    money=money+addmoney
    print(f"您的余额为{money}")
#取款
def get_my_money():
    global money
    print("--------取款--------------")
    getmoney=input("请输入您要取得的金额")
    money=money-getmoney
    print(f"您的余额为{money}")

def main():
    print("-----主菜单------")
    print("-----请选择您要进行的操作------")
    print("查询余额\t\t[输入1]")
    print("存款\t\t[输入2]")
    print("取款\t\t[输入3]")
    print("返回\t\t[输入4]")
    return input("请输入您的选择：")


#设置无限循环：确保此程序不退出
while True:
    keyboard_input = main()
    if keyboard_input == "1":
        look_my_money()
        continue    #通过continue继续下一次循环，一进来就是回到了主菜单

    elif keyboard_input == "2":
        add_my_money()
        continue

    elif keyboard_input == "3":
          get_my_money()
          continue

    else:
        break





