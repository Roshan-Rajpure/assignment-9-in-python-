
def average(*args):
    total = 0
    count = 0

    for i in args:
        total = total + i
        count = count + 1

    avg =total/count
    return avg

print(average(10,20,30,40))

