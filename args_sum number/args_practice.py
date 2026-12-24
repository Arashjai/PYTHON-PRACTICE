def args_sum(*args) :
    adad = 0
    for i in args :
        adad += i
    return adad
number = args_sum(7, 3, 2, 1, 9)    
print(number)