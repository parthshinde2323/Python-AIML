def chk_len(string):
    str_len = 0
    for char in string:
        str_len+=1
    return str_len

print(chk_len(input("Enter a string :")))