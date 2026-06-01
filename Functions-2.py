#print vs return

#print--->   print just shows the human user output in a console.
#return--->  return is used to terminate the fuction and gives back a value from the function.


'''def cal(a,b):
    print(a+b)
cal(3,4)'''



'''def cal(a,b):
    return a+b
print(cal(5,6))'''



'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
add(5,7)'''




'''def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return c
    #return d
    #return e
    return c,d,e
print(add(2,4))'''





#keyword and positional arguments
'''def Details(id,name,mailid):
    id=10
    name="dinesh"
    mailid="dinesh@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''


'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="dinesh",mailid="dinesh@gmail.com")
Details(id=30,name="suresh",mailid="s@gmail.com")
Details(40,"ramesh","r@gmail.com")
Details("ganesh","g@gmail.com",50)
Details(name="rajesh",mailid="rajesh@gmail.com",id=90)'''



#default aruguments

'''def grocery(items,price):
    print("items is %s" %items)
    print("price is %.2f" %price)
grocery("rice",2000)'''


'''def grocery(items="sugar",price=100):
    print("items is %s" %items)
    print("price is %.2f" %price)
grocery()'''

'''def grocery(items,price=200):
    print("items is %s" %items)
    print("price is %.2f" %price)
grocery("dhal")'''

'''def grocery(items="ghee",price):
    #non def arg follows def arg
    print("items is %s" %items)
    print("price is %.2f" %price)
grocery(500)'''

#task
#cake,price,qty

'''def bakery(cake,price,qty):
    print("cake is %s" %cake)
    print("price is %.f" %price)
    print("qty is %.f" %qty)
bakery("chocolate",1500,2)'''


'''def bakery(cake="chocolate",price=1500,qty=3):
    print("cake is %s" %cake)
    print("price is %.f" %price)
    print("qty is %.f" %qty)
bakery()'''

'''def bakery(cake,price,qty=5):
    print("cake is %s" %cake)
    print("price is %.f" %price)
    print("qty is %.f" %qty)
bakery("chocolate",1500)'''



'''def bakery(cake="chocolate",price,qty):
    print("cake is %s" %cake)
    print("price is %.f" %price)
    print("qty is %.f" %qty)
bakery(1800,8)'''




