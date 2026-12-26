my_list = [10, 15, 20, 25, 30, 35]

even_count = len(list(filter(lambda num: num % 2 == 0, my_list)))

print("Count of even numbers:", even_count)