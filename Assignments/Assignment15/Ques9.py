from functools import reduce

my_list = [2, 3, 4, 5]

product = reduce(lambda a, b: a * b, my_list)

print("Product of all elements:", product)