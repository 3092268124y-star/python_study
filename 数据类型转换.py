# 数据类型转换，将会是我们以后经常使用的功能。如:
# 从文件中读取的数字，默认是字符串，我们需要转换成数字类型
# 后续学习的input()语句，默认结果是字符串，若需要数字也需要转换将数字转换成字符串用以写出到外部系统
# 等等

#将数字类型转换为字符串
num_str=str(11)
print(type(num_str),num_str)

float_str=str(12.345)
print(type(float_str),float_str)

#将字符串转换成数字
num=int("11")
print(type(num),num)

num2=float("12.345")
print(type(num2),num2)

#错误示例，想要将字符串转换成数字，必须要求字符串内的内容都是数字
# num3=int("黑马程序员")
# print(type(num3),num3)

#整数转浮点数
float_num=float(11)
print(type(float_num),float_num)

#浮点数转整数
int_num=int(12.345)
print(type(int_num),int_num)


#任何类型都可以转换成字符串

#字符串并不是都可以随意转换成数字，当字符串你内必须只有数字才可以

#浮点数转整数会丢失精度，小数部分没了