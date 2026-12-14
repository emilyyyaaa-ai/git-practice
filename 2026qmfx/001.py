#递归求阶乘
def fact(n):
    if n <= 0:
        return  1
    return n * fact(n - 1)

print(fact(int(input())))
