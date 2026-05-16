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
    addmoney=int(input("请输入您要存的金额"))
    money=money+addmoney
    print(f"您的余额为{money}")
#取款s
def get_my_money():
    global money
    print("--------取款--------------")
    getmoney=int(input("请输入您要取得的金额"))
    if getmoney<=money:
        money=money-getmoney
        print(f"取款成功，您的余额为{money}")
    else:
        print("抱歉，您的余额不足，取款失败！")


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