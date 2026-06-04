#global and local variable
'''
#---->  a variable is inside the fucntion and outside the function
        is called global and local variables.
#---->  a variable is defined above the  function and it is accessable
        to the entire gobal space is called global variable
#---->  a variable is defined inside the fucntion is called local variable.'''


#first case of global variable
'''a=2
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''


#second case if global variable
'''a=2
def check1():
    a=5
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''

#third case of both global and local variables
'''a=4
b=8
def check2():
    a=6
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is ",b)
check2()
print("a value is",a)
print("b value is",b)'''


#usage of global keyword
'''---> when user wants to access the global variable inside the function directly can carry forword
the updated value even outside the function we need to use global keyword.'''

'''a=5
def final():
    global a,b
    print("inside value is",a)
    a=7
    print("updates value is",a)
    b=15
    b=a+b
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''



#ASCII
'''
#chr()
print(chr(90))
print(chr(65))
print(chr(23))
print(chr(91))

#ord()
print(ord("a"))
print(ord("d"))
print(ord("g"))'''


#task
'''for i in range(65,91):
    print(chr(i),end=" ")'''

'''for i in range(97,123):
    print(chr(i),end=" ")'''


'''name=str(input())
for i in name:
    print(i,ord(i))'''

'''for i in range(ord("A"),ord("Z")+1):
    print(chr(i),end=" ")
    print(ord(chr(i)))'''



