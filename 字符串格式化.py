# 变量过多，拼接起来实在是太麻烦了
# 字符串无法和数字或者其他类型完成拼接

#通过占位的形式，完成拼接
name="黑马程序员"
message="学it来：%s"% name
print(message)

#通过占位的形式，完成数字和字符串的拼接
class_num=57
avg_salary=10086
message="班上一共有%s个人，平均工资是%s"%(class_num,avg_salary)
print(message)


#   %s  将内容转换成字符串，放入占位位置
#   %d  将内容转换成整数，放入占位位置
#   %f  将内容转换成浮点型，放入占位位置

name="传智播客"
setup_year=2008
stock_price=19.99
message="%s,成立于：%d，我今天的股价是：%f"%(name,setup_year,stock_price)
print(message)



#快速写法,不限数字类型，不做精度控制
name="传智播客"
setup_year=2008
stock_price=19.99

print(f"我是{name}，我成立于{setup_year}，我今天的股价是{stock_price}")



#字符串格式化，表达式的格式化
#意思就是不设置变量，直接输出
print("1*1的结果是：%d"%(1*1))
print(f"1*2的结果是：{1*2}")



#练习
# name,公司名
# stock_price
# 当前股价stock_code，股票代码
# stock_price_daily_growth_factor，股票每日增长系数，浮点数类型，比如1.2
# growth_days，增长天数
#计算经过grown_days天增长后，股价达到了多少钱
#使用字符串换格式化进行输出，如果都是浮点数，要求小数点精度2位数

#定义需要的变量
name="传智播客"
stock_price=19.99
stock_code="003032"
#股票 价格 每日 增长 因子
stock_price_daily_factor=1.2
growth_days=7

finally_stock_price=stock_price*stock_price_daily_factor**growth_days

print(f"公司{name}，股票代码{stock_code}，当前股价{stock_price}")
print("每日增长系数：%.1f，经过%d天的增长后，股价达到了：%.2f"%(stock_price_daily_factor,growth_days,finally_stock_price))




#字符串拼接

#字符串字面量之间的拼接
print("学it来黑马"+"月薪过万")

#字符串字面量和字符串变量的拼接
name="黑马程序员"
address="建材城东路9号院"
print("我是："+name+",我的地址是："+address)



#当字符串里面是纯数字时
# name="黑马程序员"
# address="建材城东路9号院"
# tel=19579592283
# print("我是："+name+",我的地址是："+address+"我的电话是："+tel)

#无法和非字符串类型进行拼接



#字符串的延申

#演示字符串的三种定义方式
#单引号定义法
#双引号定义法
#三引号定义法

#单引号定义法
name='黑马程序员'
print(type(name))

#双引号定义法
name="黑马程序员"
print(type(name))

#三引号定义法,写法和多行注释是一样的
name="""
我是
一个
大帅哥

"""
print(type(name))






#思考：如果我想要定义的字符串本身，是包含：单引号、双引号本身，该如何写？

#单引号定义法，可以内含双引号
#双引号定义法，可以内含单引号
#可以使用转移字符（\）来将引号接触效用，变成普通字符串


