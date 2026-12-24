def skyline(*args):
    taller_num = 0
    for i in args :
        if i > taller_num :
            taller_num = i 
    return taller_num
numbers = skyline(3, 7, 15, 2, 9)
print(numbers)        
#or write this:
def skyline(*args):
    if len(args) == 0:
        return 0
    return max(args)

numbers = skyline(3, 7, 15, 2, 9)
print(numbers)#