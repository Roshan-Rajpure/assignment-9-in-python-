

def voting(age):
    if(age>=18):
        return "eligible for voting "
    else:
        return "not eligble for voting "

age = int(input("enter age "))
print(voting(age))