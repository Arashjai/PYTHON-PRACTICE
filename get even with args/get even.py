def pick_evens(*args) :
    even_number = []
    for i in args :
        if i % 2 == 0 :
            even_number.append(i)
    return even_number
list_of_number = pick_evens (1, 2, 3, 4, 5, 6)
print (list_of_number)    