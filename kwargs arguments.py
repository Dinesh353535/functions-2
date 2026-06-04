#kwargs(**)
'''def check(**a):
    print(a)
    print(type(a))
check()
details={"idnos":[10,20,30],
         "names":["dinesh","ravi","sonu"],
         "status":["p","a","p"]}
check(**details)'''

'''def check(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
check()
details={"idnos":[10,20,30],
         "names":["dinesh","ravi","sonu"],
         "status":["p","a","p"]}
check(**details)'''


#task---both * and ** usage

'''def final(*a,**b):
    d=3#crearting a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(4,3,5,6,8.9,1.3,"dinesh",5+9j,True,False)
details={"idnos":[10,20,30],
         "names":["dinesh","ravi","sonu"],
         "status":["p","a","p"]}
final(*data,**details)'''

