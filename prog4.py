
def operation(x,y):
    add = x+y
    sub = x-y
    mul = x*y
    div = x/y
    mod = x%y
    flor= x//y

    return add,sub,mul,div,mod,flor

x = int(input("enter no 1 : "))
y = int(input("enter no 2 : "))
print(operation(x,y))