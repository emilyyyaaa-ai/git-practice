sum1 = 0
sum2 = 0
for i in range(1,1001):
    if i % 2 == 1:
        sum1 += i ** 2
    else:
        sum2 += i ** 2
print(sum1,sum2)
