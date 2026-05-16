#while循环语句
from python的判断语句 import guess_num

i=1
sum=1
while i<=100:
    i+=1
    sum=sum+i
print(sum)


#设置一个范围1~100的随机整数变量，通过while循环，配合input语句，判断输入的数字是否等于随机数

#无限次机会，直到猜中为止
#每一次猜不中都会提示大了或者小了
#猜完数字后，提示猜了几次

# 无限次机会，终止条件不适合用数字累加来判断
# 可以考虑布尔类型本身（true or false）
# 需要提示几次猜中，就需要提供数字累加功能
# 随机数可以用
# import random
# num=random.randint(1,100)



import random
num=random.randint(1,100)
sum=1
guess_num=int(input("请输入你猜的数字"))
while guess_num!=num:
    sum+=1
    print("你猜错了")
    if guess_num>num:
        print("猜大了")
    else:
        print("猜小了")
    guess_num = int(input("请再次输入你猜的数字"))
print("你猜对了")
print(f"你猜了{sum}次")




# 向小美表白，连续一百天，每天送10次玫瑰花
i = 1
while i <= 100:
    print("我喜欢你")
    print(f"这是第{i}次")
    i+=1
    j = 1
    while j <= 10:
        print(f"送你{j}朵玫瑰花")
        j += 1

print("小美喜欢我了")


#补充知识-print输出不换行
print("hello")
print("world")

#在即将完成的案例中，我们需要使用print语句，输出不换行的功能
print("hello",end='')
print("world",end='')#在后面加上end=‘’就可以实现不换行

#补充知识-制表符\t

print("hello world")
print("you best")

print("hello\tworld")
print("you\tbest")


#练习案例-打印九九乘法表

#1.控制行的循环
#2.控制每一行输出的循环j<=i

i=1

while i<=9:
    j = 1
    while j<=i:
        print(f"{i}*{j}={i*j}\t",end='')
        j+=1
    i+=1

    print("\n")



