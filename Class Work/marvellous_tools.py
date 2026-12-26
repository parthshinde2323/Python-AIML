def filterX(task , Elements):
    result = []
    for no in Elements :
        ret = task(no)
        if ret:
            result.append(no)
    return result

def mapX(task,Elements):
    result = []
    for no in Elements:
        ret = task(no)
        result.append(ret)
    return result

# [3,5,7,9]
def reduceX(task,elements):
    ret = 0
    for no in elements:
        ret = task(ret,no)
    return ret