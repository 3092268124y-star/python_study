#如果一个函数有两个return，程序该如何执行
def return_num():
    return 1
    return 2



result = return_num()
print(result)  #1

#只执行了第一个return，原因是因为return可以退出当前函数，导致return下方的代码不执行


#如果一个函数要有多个返回值，该如何书写代码？

def test_return():
    return 1,2,3


x,y,z = test_return()
print(x)    #结果1
print(y)    #结果2
print(z)    #结果3


#函数的多种传参方式
    # 位置参数
    # 关键字参数
    # 缺省参数
    # 不定长参数


#位置参数：调用函数时根据函数定义的参数位置来传递参数

def user_info(name,age,gender):
    print(f"您的名字是{name}，年龄是{age}，性别是{gender}")

user_info("tom",20,"男")

#注意：
    # 传递的参数和定义的参数的顺序及个数必须一致



#关键字参数：函数调用时通过”键=值“形式传递参数
#作用：可以让函数更加清晰、容易使用，同时也清除了参数书的顺序需求

def user_info(name,age,gender):
    print(f"您的名字是{name}，年龄是{age}，性别是{gender}")


#关键字传参
user_info(name = "小明",age = 20,gender = "男")
# 可以不按照固定顺序
user_info(age = 20,gender = "男",name = "小明")
# 可以和位置参数混用，位置参数必须在前，且匹配参数顺序
user_info("小明",age = 20,gender = "男")  # 注意：函数调用时，如果有位置参数时，位置参数必须在关键字参数的前面，但关键字参数之间不存在先后顺序


#缺省参数（默认值）
def user_info(name,age,gender = "男"):
    print(f"姓名是:{name},年龄是：{age}，性别是：{gender}")

user_info("小天",13)
user_info("小天",13,gender = "女")  #默认值必须在最后，gender默认值是女


#不定长参数：不定长参数也叫可变参数，用于不确定调用的时候会传递多少个参数(不传参也可以)的场景
    # 作用：当调用函数是不确定参数个数时，可以使用不定长参数
    # 不定长参数的类型：
        # 1.位置传递
        # 2.关键字传递


#不定长 - 位置不定长，*号
def user_info(*args):   # 可以传入任意个数的参数，可以是0个 1个 10个
    print(f"arge参数的类型是：{type(args)}，内容是{args}")

user_info(1,2,3,"TOM","男孩")

    # 注意：传进的所有参数都会被arge变量收集，它会根据传进参数的位置合并为一个元组(tuple),arge是元组类型，这就是位置传递



#不定长 - 关键字不定长，**号
def user_info(**kwargs):  # 可以传进任意数量的参数，但是必须满足键值对的形式
        print(f"args参数的类型是：{type(kwargs)},内容是{kwargs}")


#(”name“：”TOM“，”age“：18，”id“：110)
user_info(name = "tom",age = 18,id = 110)   # **kwargs传递是以字典的形式传递，要以key=value的形式传递





#匿名函数
    # 掌握函数作为参数去传递

#在前面的函数学习中，我们一直使用的函数，都是接受数据作为参数传入：
    # 数字
    # 字符串
    # 字典、列表、元组等

#如下代码：
def test_func(compute):
    result = compute(1,2)    # compute是一个函数,函数的嵌套
    print(result)

def compute(x,y):
    return x + y


test_func(compute)  # 结果3

#函数compute，作为参数，传入了test_func函数中使用
    # test_func需要一个函数作为参数传入，这个函数需要接收2个数字进行计算，计算逻辑由这个被传入参数决定
    # compute函数接收2个数字对其进行计算，compute函数作为参数，传递给了test_func函数使用
    # 最终，在test_func函数内部，由传入compute函数，完成了对数字的计算操作
# 所以这是一种计算逻辑的传递，而非数据的传递
# 上层函数只是说给你两个数，至于这两个数怎么执行是下面函数的事情



# 定义一个函数，接收另一个函数作为传入参数

def test_func(compute):
    result = compute(1,2)
    print(f"compute参数的类型是{type(compute)}")
    print(f"计算结果：{result}")

# 定义一个函数，准备作为参数传入另一个函数
def compute(x,y):
    return x + y

# 调用，并传入函数
print("-------------------")
test_func(compute)




#lambda匿名函数
    # 函数的定义中
        # def关键字，可以定义带有名称的函数
        # lambda关键字，可以定义匿名函数(无名称)
    #有名称的函数可以基于名称重复使用
    #无名称的匿名函数，只可临时使用一次

#匿名函数定义语法：
    #lambda传入参数：函数体(一行代码)
        #lambda是关键字，表示定义匿名函数
        #传入参数表示匿名函数的形式参数，如:x,y表示接收2个形式参数
        #函数体，就是函数的执行逻辑，要注意：只能写一行，无法写多行代码


        































