# * is used to unpack the elements
'''a=[10,20,30,40,50]
print(a)
print(*a)'''


'''a=(10,20,30,40,50)
print(a)
print(*a)'''


'''a={10,20,30,40,50}
print(a)
print(*a)'''



'''a={"year":2026,"month":"may"}
print(a)
print(*a)'''

'''a="codegnan"
print(a)
print(*a)'''



'''a,b,c=2,3,4,5,6,7,8
print(a)
print(b)
print(c)'''#error

'''a,b,c=2,3,4
print(a)
print(b)
print(c)'''



'''*a,b,c=2,3,4,5,6,7,8
print(*a)
print(b)
print(c)'''



'''a,b,c="codegnan"
print(a)
print(b)
print(c)'''#error

'''a,b,c="cod"
print(a)
print(b)
print(c)'''



'''a,*b,c="codegnan"
print(a)
print(*b)
print(c)'''




#task
'''
def calculate(c):
    if c=="add":
        sum=a+b
        return sum
    elif c=="sub":
        diff=a-b
        return diff
    elif c=="mul":
        mul=a*b
        return mul
    else:
        print("invalid input")
a=int(input())
b=int(input())
option=str(input())
result=calculate(option)
print(result)'''




'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while True:
    a=int(input("enter the a value:"))
    b=int(input("enter the b value:"))
    option=int(input(''choose options: 1.add\n 2.sub\n 3.mul''))
    if option==1:
        add()
    elif option==2:
        sub()
    elif option==3:
        mul()
    else:
        print("invalid input")'''




#task-2

'''def split_bill():
    members=int(input("enter the members:"))
    amount=int(input("enter the amount:"))
    split=amount//members
    print("split is:",split)
split_bill()'''




'''def split_bill():
    members=int(input("enter the members:"))
    amount=int(input("enter the amount:"))
    split=amount//members
    print("split is {}".format (split))
split_bill()'''




'''def split_bill():
    members=int(input("enter the members:"))
    amount=int(input("enter the amount:"))
    split=amount//members
    print("split is {}".format (split))
    print(f"split bill is {split}")
split_bill()'''





#variable length arguments
'''----->  variable lenght arguments are automatically stores in tuple and we use star arguments.'''



'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7,8)
b=[4,5,6,7,8,9]
check(*b)
c={7,8,9,10}
check(*c)
d={"name":"dinesh","city":"vij"}
check(*d)'''




'''def check1(*a):
    d=2#crearting a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6,7)
check1(1,3,5,7,9,1.2,2.3)
check1(4,3,5,6,8.9,1.3,"dinesh",5+9j,True,False)'''





'''#max()
print(max(5,6,7,8,9,10,20))
#min()
print(min(3,4,5,6,7,8,9,10))
a=3,4,5,6,7,8,9
print(sum(a))'''


    
    

