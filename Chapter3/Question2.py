numbers = [1, 2, 3, 4, 5, 6, 7]
odd_squares = list(map(lambda x: x**2, filter(lambda x: x % 2 != 0, numbers)))
print(odd_squares)  # [1, 9, 25, 49]
