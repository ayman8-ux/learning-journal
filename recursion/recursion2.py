def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)
print(power(2, 3))

def length (items):
    if items == []:
        return 0
    return  1 + length(items[1:])
print(length([4, 66, 7, 5]))