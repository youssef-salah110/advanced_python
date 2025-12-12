def my_reduce(func, iterable, initializer=None):
    it = iter(iterable)
    if initializer is None:
        value = next(it)
    else:
        value = initializer
    for element in it:
        value = func(value, element)
    return value
print(my_reduce(lambda x, y: x + y, [1, 2, 3, 4]))  
